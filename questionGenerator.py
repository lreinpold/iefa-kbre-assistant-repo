from openai import OpenAI
import os
from dotenv import load_dotenv
import threading
import time
import logging
from datetime import datetime
import json

# --- Configuration ---
CONFIG = {
    # Test mode settings
    "TEST_MODE": False,  # Enable test mode for more detailed logging
    "REASONING_ENABLED": False,  # Enable/disable the continuous background reasoning agent
    "ENABLE_INTER_PHASE_REASONING": True, # Enable/disable reasoning between phases
    "ENABLE_CONSOLE_LOGGING": False,  # Enable/disable logging to console
    
    # Log loading settings (set to None to start fresh)
    "LOAD_LOG_PATH": None,
    #"LOAD_LOG_PATH": "logs/conversation_history_20250602_212921.json",   # Path to a conversation_history_...json log file to load state from
    "TARGET_PHASE_IDX": 0,  # 0-based index of the phase to start at when loading from a log
    
    # File paths
    "KNOWLEDGE_FILE_PATH": "prompts/EnergyFlexibilityKnowledge.pdf",
    "INTRODUCTION_FILE": "introduction.txt",
    "GENERATE_INSTRUCTIONS_CHAT_FILE": "generate_instructions_chat.txt",
    "GENERATE_INSTRUCTIONS_REASONING_FILE": "generate_instructions_reasoning.txt",
    "TASK_DESCRIPTION_REASONING_FILE": "task_description_reasoning.txt",
    "TASK_DESCRIPTION_REQUIREMENTS_ASSESSOR_FILE": "TASK_DESCRIPTION_REQUIREMENTS_ASSESSOR_FILE.txt",
    
    # Phase configuration
    "PHASE_CONFIG": [
        {"name": "Subsystem Identification", "question_file": "Questions_Subsystems.txt"},
        {"name": "Constraints, Restrictions, and Dependencies", "question_file": "Questions_Constraints.txt"},
        {"name": "Sensors", "question_file": "Questions_Sensors.txt"},
        # Example Requirements Check Phase - adjust as needed
        {"name": "Sensor Requirements Check", "type": "requirements_check", "requirements_file": "Requirements_Sensors.txt"},
        # Add more phases here as needed
    ]
}

# Load environment variables and initialize client
load_dotenv(dotenv_path=".env")
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def _load_file_content_global(filepath):
    """Helper function to load content from a file."""
    try:
        with open(filepath, "r", encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        logging.error(f"Error: File not found at {filepath}")
        return "" # Return empty string or raise an exception
    except Exception as e:
        logging.error(f"Error reading file {filepath}: {e}")
        return ""

# Load all text content from files
INTRODUCTION_TEXT = _load_file_content_global(CONFIG["INTRODUCTION_FILE"])
GENERATE_INSTRUCTIONS_CHAT_TEXT = _load_file_content_global(CONFIG["GENERATE_INSTRUCTIONS_CHAT_FILE"])
GENERATE_INSTRUCTIONS_REASONING_TEXT = _load_file_content_global(CONFIG["GENERATE_INSTRUCTIONS_REASONING_FILE"])
TASK_DESCRIPTION_REASONING_TEXT = _load_file_content_global(CONFIG["TASK_DESCRIPTION_REASONING_FILE"])
TASK_DESCRIPTION_REQUIREMENTS_ASSESSOR_TEXT = _load_file_content_global(CONFIG["TASK_DESCRIPTION_REQUIREMENTS_ASSESSOR_FILE"])

def setup_files(file_paths):
    # Upload files directly
    files = []
    for path in file_paths:
        file = client.files.create(
            file=open(path, "rb"),
            purpose="assistants"
        )
        files.append(file)
    return files

def create_assistants(initial_questions_content, vector_store_id):
    """Creates the chat, reasoning, and requirements assessor assistants."""
    # Create chat assistant
    chat_assistant_instructions = f"""{INTRODUCTION_TEXT}

        {initial_questions_content}

        {GENERATE_INSTRUCTIONS_CHAT_TEXT}"""
    
    chat_assistant = client.beta.assistants.create(
        name="Industrial Energy Flexibility Expert",
        instructions=chat_assistant_instructions,
        tools=[{"type": "file_search"}],
        model="gpt-5.2", # Updated model as per request
        tool_resources={"file_search": {"vector_store_ids": [vector_store_id]}},
    )
    
    # Create reasoning assistant
    reasoning_assistant_instructions = f"""{INTRODUCTION_TEXT}

        {TASK_DESCRIPTION_REASONING_TEXT}

        {initial_questions_content}
        
        {GENERATE_INSTRUCTIONS_REASONING_TEXT}"""
        
    reasoning_assistant = client.beta.assistants.create(
        name="Reasoning Expert",
        instructions=reasoning_assistant_instructions,
        tools=[{"type": "file_search"}],
        model="gpt-5.2", # Updated model as per request
        tool_resources={"file_search": {"vector_store_ids": [vector_store_id]}},
    )
    
    # Create Requirements Assessor assistant
    requirements_assessor_instructions = f"""{INTRODUCTION_TEXT}

{TASK_DESCRIPTION_REQUIREMENTS_ASSESSOR_TEXT}""" # No initial questions for this one, its task is specific
        
    requirements_assessor_assistant = client.beta.assistants.create(
        name="Requirements Assessor",
        instructions=requirements_assessor_instructions,
        tools=[{"type": "file_search"}], # Giving access to knowledge base
        model="gpt-5.2", # Updated model as per request
        tool_resources={"file_search": {"vector_store_ids": [vector_store_id]}},
    )
    
    return chat_assistant, reasoning_assistant, requirements_assessor_assistant

class ChatManager:
    def __init__(self, chat_assistant, reasoning_assistant, requirements_assessor_assistant, phase_config, 
                 test_mode=False, reasoning_enabled=True, 
                 enable_inter_phase_reasoning=True,
                 load_log_path=None, target_phase_index_to_load=None):
        self.chat_assistant = chat_assistant
        self.reasoning_assistant = reasoning_assistant
        self.requirements_assessor_assistant = requirements_assessor_assistant
        self.thread = None
        self.last_analyzed_user_message_id = None
        self.running = True
        self.test_mode = test_mode
        self.reasoning_enabled = reasoning_enabled
        self.config_enable_inter_phase_reasoning = enable_inter_phase_reasoning
        
        self.phase_config = phase_config
        self.current_phase_index = 0
        self.current_questions_content = ""
        self.current_inter_phase_analysis = "" # To store the result of inter-phase reasoning
        self.current_requirements_assessment_text = "" # To store the initial assessment from Requirements Assessor
        self.historical_messages_from_log = None # To store messages loaded from log
        self.is_loading_from_log = False
        
        # Setup logging
        self.setup_logging()
        self.conversation_history = []

        if load_log_path and target_phase_index_to_load is not None:
            self.is_loading_from_log = True
            self.logger.info(f"Attempting to load state from log: {load_log_path} for target phase index: {target_phase_index_to_load}")
            messages, phase_idx_before, inter_phase_analysis_for_prior_phase = self.load_state_from_json_log(load_log_path, target_phase_index_to_load)
            
            if messages is not None:
                self.historical_messages_from_log = messages
                # Set current_phase_index to the phase *before* our target phase.
                # handle_next_command will then increment it to the target_phase_index.
                self.current_phase_index = phase_idx_before 
                # Load questions for this pre-target phase to correctly set up the state before handle_next_command.
                if self.current_phase_index >= 0 and self.current_phase_index < len(self.phase_config):
                    self.current_questions_content = self._load_file_content(self.phase_config[self.current_phase_index]["question_file"])
                    # Store the inter-phase analysis that led into this pre-target phase, if any was loaded.
                    # This might be useful context, but handle_next_command will generate the *new* one for the target phase.
                    self.current_inter_phase_analysis = inter_phase_analysis_for_prior_phase 
                elif target_phase_index_to_load == 0: # Special case for starting fresh at phase 0 via log mode
                    self.current_phase_index = -1 # So handle_next_command takes it to 0
                    self.current_questions_content = ""
                    self.current_inter_phase_analysis = ""
                else:
                    self.logger.error(f"Failed to set up pre-target phase state from log. Invalid phase_idx_before: {phase_idx_before}")
                    # Fallback to normal start or handle error appropriately
                    self.is_loading_from_log = False 
                self.logger.info(f"Successfully prepared to load from log. Messages: {len(self.historical_messages_from_log)}, pre-target phase index: {self.current_phase_index}")
            else:
                self.logger.error(f"Failed to load state from log file: {load_log_path}. Starting a fresh session.")
                self.is_loading_from_log = False
                # Fallback to normal start: load initial questions for phase 0
                self.current_phase_index = 0
                if self.phase_config:
                    self.current_questions_content = self._load_file_content(self.phase_config[0]["question_file"])
                else:
                    self.logger.warning("Phase configuration is empty during fallback.")
                    self.current_questions_content = "No questions loaded."
        else:
            # Normal startup: Load initial questions for the first phase (index 0)
            self.current_phase_index = 0
            if self.phase_config:
                self.current_questions_content = self._load_file_content(self.phase_config[0]["question_file"])
            else:
                self.logger.warning("Phase configuration is empty. No questions loaded.")
                self.current_questions_content = "No questions loaded due to empty phase configuration."

    @staticmethod
    def _load_file_content(filepath):
        """Helper method to load content from a file."""
        try:
            with open(filepath, "r", encoding='utf-8') as file:
                return file.read()
        except FileNotFoundError:
            # Log error using the class's logger if available, otherwise global logging
            logger = logging.getLogger('chat_system') if logging.getLogger('chat_system').hasHandlers() else logging
            logger.error(f"Error: File not found at {filepath}")
            return f"Error: Content for {filepath} not found."
        except Exception as e:
            logger = logging.getLogger('chat_system') if logging.getLogger('chat_system').hasHandlers() else logging
            logger.error(f"Error reading file {filepath}: {e}")
            return f"Error reading content from {filepath}."
        
    def setup_logging(self):
        # Create timestamp for log files
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Setup main logger
        self.logger = logging.getLogger('chat_system')
        self.logger.setLevel(logging.DEBUG if self.test_mode else logging.INFO)
        
        # Remove any existing handlers
        self.logger.handlers = []
        
        # File handler for detailed logs - using UTF-8 encoding
        fh = logging.FileHandler(f'logs/chat_system_{timestamp}.log', encoding='utf-8')
        fh.setLevel(logging.DEBUG if self.test_mode else logging.INFO)
        
        # Create formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        
        # Add file handler only
        self.logger.addHandler(fh)
        
        # Disable OpenAI API request logging
        logging.getLogger('openai').setLevel(logging.WARNING)
        logging.getLogger('urllib3').setLevel(logging.WARNING)
        logging.getLogger('httpx').setLevel(logging.WARNING)
        
        # Disable other noisy loggers
        logging.getLogger('asyncio').setLevel(logging.WARNING)
        logging.getLogger('websockets').setLevel(logging.WARNING)
        
        self.logger.debug("Logger initialized with test mode: %s", self.test_mode)

    def log_interaction(self, interaction_type, content, metadata=None):
        """Log interactions to file only, no console output."""
        interaction = {
            'timestamp': datetime.now().isoformat(),
            'type': interaction_type,
            'content': content,
            'metadata': metadata or {}
        }
        self.conversation_history.append(interaction)
        
        # Log to file only
        try:
            self.logger.info(f"{interaction_type}:\n{content}")
        except UnicodeEncodeError:
            cleaned_content = content.encode('ascii', 'ignore').decode('ascii')
            self.logger.info(f"{interaction_type}:\n{cleaned_content}")

    def save_conversation_history(self):
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'logs/conversation_history_{timestamp}.json'
        with open(filename, 'w') as f:
            json.dump(self.conversation_history, f, indent=2)
        self.logger.info(f"Conversation history saved to {filename}")

    def start_chat(self):
        if self.is_loading_from_log:
            self.logger.info(f"Starting chat from loaded log state. Target phase was {self.current_phase_index + 1}. Creating thread with {len(self.historical_messages_from_log)} messages.")
            if not self.historical_messages_from_log: # Add a default initial assistant message if log was empty (e.g. target_phase 0)
                 self.historical_messages_from_log = [{
                    "role": "assistant", 
                    "content": "Starting session (loaded at phase 0). Please describe the system."
                }]
            self.thread = client.beta.threads.create(messages=self.historical_messages_from_log)
            print("\n" + "="*50)
            print(f"ASSISTANT: Session loaded from log. Attempting to start at phase {self.current_phase_index + 1}.")
            print("The conversation history from the log has been loaded into the current session.")
            print("Proceeding to inter-phase reasoning and setup for the target phase...")
            print("="*50 + "\n")
            # Now call handle_next_command. This will increment current_phase_index to the target phase,
            # load its questions, perform inter-phase reasoning, and set instructions.
            self.handle_next_command() 
            if not self.running:
                self.logger.info("Exiting after loading log as target phase was already completed or invalid.")
                return # Exit start_chat early
        else:
            # Initialize chat thread for a fresh start
            initial_phase_name = self.phase_config[0]['name'] if self.phase_config else "Initial Phase"
            initial_message = f"Welcome! We will discuss your system in phases. We're starting with: '{initial_phase_name}'. Please describe the system you intend to operate energy-flexibly?"
            
            self.thread = client.beta.threads.create(
                messages=[
                    {"role": "assistant", "content": initial_message},
                ]
            )
            
            # Display initial message
            print("\n" + "="*50)
            print("Assistant:")
            print(initial_message)
            print("="*50 + "\n")
                
            # Set initial instructions for the very first phase (Phase 0)
            self._set_phase_instructions()
        
        # Start the chat thread
        chat_thread = threading.Thread(target=self.chat_loop)
        chat_thread.start()
        
        # Only start reasoning thread if reasoning is enabled
        if self.reasoning_enabled:
            reasoning_thread = threading.Thread(target=self.reasoning_loop)
            reasoning_thread.start()
            self.logger.info("Reasoning agent is active")
        else:
            self.logger.info("Reasoning agent is disabled")

    def chat_loop(self):
        self.logger.debug("Starting chat loop")
        while self.running:
            try:
                current_phase_config = {}
                current_phase_display_name = "N/A"
                current_phase_type = None
                if self.current_phase_index < len(self.phase_config):
                     current_phase_config = self.phase_config[self.current_phase_index]
                     current_phase_display_name = current_phase_config['name']
                     current_phase_type = current_phase_config.get("type")

                # Get user input (only displayed once when entered)
                user_input = input(f"\nYou (Phase: {current_phase_display_name}): ").strip()
                                
                if user_input.lower() == "quit":
                    self.logger.info("Quit command received, stopping chat loop")
                    self.running = False
                    self.save_conversation_history()
                    break

                if user_input.lower() == "next":
                    self.handle_next_command()
                    if not self.running:
                        break
                    continue

                # Log user input to file only
                self.log_interaction('user_input', user_input)

                # Send message and get response
                client.beta.threads.messages.create(
                    thread_id=self.thread.id,
                    role="user",
                    content=user_input
                )

                run = client.beta.threads.runs.create_and_poll(
                    thread_id=self.thread.id,
                    assistant_id=self.chat_assistant.id
                )

                # Get assistant's response
                messages = list(client.beta.threads.messages.list(thread_id=self.thread.id))
                assistant_response = messages[0].content[0].text.value
                
                # Display assistant's response once
                print("\nAssistant:")
                print(assistant_response)
                
                # Log assistant response to file only
                self.log_interaction('assistant_response', assistant_response, {
                    'run_id': run.id,
                    'thread_id': self.thread.id
                })

            except Exception as e:
                self.logger.error(f"Error in chat loop: {str(e)}", exc_info=True)

    def reasoning_loop(self):
        self.logger.debug("Starting reasoning loop")
        while self.running:
            # Check if current phase is a requirements_check phase
            current_phase_is_requirements_check = False
            if self.current_phase_index < len(self.phase_config):
                current_phase_config = self.phase_config[self.current_phase_index]
                if current_phase_config.get("type") == "requirements_check":
                    current_phase_is_requirements_check = True
            
            if not self.reasoning_enabled or current_phase_is_requirements_check:
                if current_phase_is_requirements_check:
                    self.logger.debug("Reasoning loop paused: Currently in a requirements_check phase.")
                time.sleep(5) 
                continue
            
            try:
                if not self.thread or not self.thread.id:
                    self.logger.debug("Reasoning loop: Main thread not yet initialized.")
                    time.sleep(5)
                    continue

                messages = list(client.beta.threads.messages.list(thread_id=self.thread.id))
                
                latest_user_message = None
                for msg in messages:
                    if msg.role == "user":
                        latest_user_message = msg
                        break
                
                if not latest_user_message or \
                   (self.last_analyzed_user_message_id and latest_user_message.id == self.last_analyzed_user_message_id):
                    time.sleep(5)
                    continue

                current_phase_name_for_log = self.phase_config[self.current_phase_index]['name'] if self.current_phase_index < len(self.phase_config) else "Unknown Phase"
                
                # Log reasoning start to file only
                self.log_interaction('reasoning_start', f"Starting new reasoning analysis for phase: {current_phase_name_for_log}")

                reasoning_run_thread = client.beta.threads.create()
                conversation_text = self.format_conversation(messages)
                
                if not conversation_text.strip():
                    self.logger.warning("No valid conversation text to analyze, skipping reasoning")
                    time.sleep(5)
                    client.beta.threads.delete(reasoning_run_thread.id)
                    continue

                latest_reasoning_response_text = self.last_reasoning_response if hasattr(self, 'last_reasoning_response') and isinstance(self.last_reasoning_response, str) else ""

                message_content = f"""Analyze the following conversation snippet that occurred during the phase '{current_phase_name_for_log}'.
The objectives for this phase are guided by these questions:
---
{self.current_questions_content}
---
Conversation:
---
{conversation_text}
---
Your previous analysis (if any) was: '{latest_reasoning_response_text}'
Please provide an updated analysis based on the latest part of the conversation and the current phase objectives."""

                client.beta.threads.messages.create(
                    thread_id=reasoning_run_thread.id,
                    role="user",
                    content=message_content
                )

                run = client.beta.threads.runs.create_and_poll(
                    thread_id=reasoning_run_thread.id,
                    assistant_id=self.reasoning_assistant.id
                )

                if run.status == 'completed':
                    reasoning_response_messages = list(client.beta.threads.messages.list(thread_id=reasoning_run_thread.id))
                    if reasoning_response_messages and reasoning_response_messages[0].content:
                        reasoning_response = reasoning_response_messages[0].content[0].text.value
                        self.last_reasoning_response = reasoning_response
                
                        # Display reasoning response once
                        print("\nReasoning Analysis:")
                        print(reasoning_response)
                        
                        # Log to file only
                        self.log_interaction('reasoning_response', reasoning_response, {
                            'run_id': run.id,
                            'thread_id': reasoning_run_thread.id,
                            'phase': current_phase_name_for_log
                        })
                    else:
                        self.logger.warning("Reasoning loop: No content in reasoning response.")
                else:
                    self.logger.error(f"Reasoning loop run failed for phase {current_phase_name_for_log} with status: {run.status}")

                client.beta.threads.delete(reasoning_run_thread.id)

                self.last_analyzed_user_message_id = latest_user_message.id

            except Exception as e:
                self.logger.error(f"Error in reasoning loop: {str(e)}", exc_info=True)
                time.sleep(10)

    @staticmethod
    def format_conversation(messages):
        formatted_messages = []
        for msg in reversed(messages): # reverse to get chronological order for display
            try:
                if msg.content and len(msg.content) > 0 and hasattr(msg.content[0], 'text'):
                    formatted_messages.append(f"{msg.role}: {msg.content[0].text.value}")
                # else:
                #     # This case might occur for non-text message parts, or if content is empty.
                #     # Decide if/how to log or represent these.
                #     formatted_messages.append(f"{msg.role}: [Message content not fully available or not text]")
            except Exception as e:
                # Ensure logger is accessible here, might need to pass it or use global if static
                # For simplicity, direct logging if ChatManager instance is not available
                logging.warning(f"Error formatting a message: {str(e)} - Message: {msg}")
                formatted_messages.append(f"{msg.role}: [Error formatting message: {str(e)}]")
        return "\n".join(formatted_messages)

    @staticmethod
    def load_state_from_json_log(log_file_path: str, target_phase_index: int):
        """
        Loads conversation history from a JSON log file up to a specific target phase.

        Args:
            log_file_path: Path to the conversation_history_...json file.
            target_phase_index: The 0-based index of the phase AT WHICH to start.
                                The method will load history UP TO THE BEGINNING of this phase.

        Returns:
            A tuple (historical_messages, phase_index_before_target, loaded_inter_phase_analysis) or (None, -1, None) on error.
            historical_messages: List of message dicts for OpenAI thread creation.
            phase_index_before_target: The phase index the system was in just before the target_phase_index.
            loaded_inter_phase_analysis: The inter_phase_analysis that was generated *for entering* the phase *before* the target phase (if applicable and found).
        """
        historical_messages = []
        phase_index_before_target = -1
        # This is to capture the analysis that led to the phase *before* the target phase, if relevant for context setup.
        # However, the primary goal is to trigger the reasoning for the *target* phase.
        loaded_inter_phase_analysis = ""

        if target_phase_index == 0:
            # Nothing to load if starting at the very first phase from scratch via log.
            # This mode is more about jumping to a *subsequent* phase.
            logging.info("Target phase is 0. No prior conversation history will be loaded from log for this target.")
            return [], -1, "" # Effectively, start fresh but acknowledge the mode.

        try:
            with open(log_file_path, 'r', encoding='utf-8') as f:
                log_data = json.load(f)
        except FileNotFoundError:
            logging.error(f"Log file not found: {log_file_path}")
            return None, -1, None
        except json.JSONDecodeError:
            logging.error(f"Error decoding JSON from log file: {log_file_path}")
            return None, -1, None
        except Exception as e:
            logging.error(f"Error reading log file {log_file_path}: {e}")
            return None, -1, None

        # We want to find the state *just before* target_phase_index begins.
        # This means we look for when 'phase_triggered_index' or 'phase_index' in instruction updates
        # equals target_phase_index.
        # All messages *before* that point are part of the history.

        for interaction in log_data:
            interaction_type = interaction.get('type')
            content = interaction.get('content')
            metadata = interaction.get('metadata', {})

            # Check if this interaction marks the beginning of the target_phase_index
            # 'inter_phase_reasoning_result' is logged when a new phase is triggered and analysis for it is done.
            # 'chat_instruction_update' or 'reasoning_instruction_update' also contains phase_index.
            # We stop accumulating messages if the log entry indicates the target phase has started or its instructions were set.
            
            # If an inter-phase reasoning result is logged for the target phase, we stop *before* it.
            if interaction_type == 'inter_phase_reasoning_result' and metadata.get('phase_triggered_index') == target_phase_index:
                phase_index_before_target = target_phase_index -1 # We are now at the state before target_phase.
                logging.info(f"Reached start of target phase {target_phase_index} (via inter_phase_reasoning_result). Loading messages up to this point.")
                # The current_inter_phase_analysis for target_phase_index will be re-calculated, so we don't load this one.
                break 
            
            # If instructions were updated for the target_phase_index, we stop *before* this log entry.
            if interaction_type in ['chat_instruction_update', 'reasoning_instruction_update'] and metadata.get('phase_index') == target_phase_index:
                phase_index_before_target = target_phase_index -1
                logging.info(f"Reached instruction update for target phase {target_phase_index}. Loading messages up to this point.")
                break

            # Accumulate user and assistant messages for the thread history
            if interaction_type == 'user_input':
                historical_messages.append({"role": "user", "content": content})
            elif interaction_type == 'assistant_response':
                historical_messages.append({"role": "assistant", "content": content})
            
            # Update phase_index_before_target based on logs before hitting the target phase markers
            if interaction_type == 'inter_phase_reasoning_result':
                # This analysis was for entering metadata.get('phase_triggered_index')
                # If this is for the phase *just before* our target phase, we might capture its analysis.
                if metadata.get('phase_triggered_index') == target_phase_index -1:
                    # This is the analysis that led into the phase we are trying to replicate *before* the target.
                    loaded_inter_phase_analysis = content 
                phase_index_before_target = metadata.get('phase_triggered_index', phase_index_before_target)
            elif interaction_type in ['chat_instruction_update', 'reasoning_instruction_update']:
                 # phase_index here is the phase for which instructions were set.
                phase_index_before_target = metadata.get('phase_index', phase_index_before_target)
            elif interaction_type == 'phase_transition_attempt':
                # This marks an attempt to move from metadata.get('current_phase_index').
                # So, the system was in metadata.get('current_phase_index').
                phase_index_before_target = metadata.get('current_phase_index', phase_index_before_target)

        if not historical_messages and target_phase_index > 0:
            logging.warning(f"No messages were loaded from the log for target_phase_index {target_phase_index}. This might indicate an issue or an empty history before this phase in the log.")
        
        # Ensure phase_index_before_target is plausible
        if phase_index_before_target == -1 and target_phase_index > 0:
             logging.warning(f"Could not reliably determine phase_index_before_target from log for target {target_phase_index}. Defaulting to target_phase_index - 1.")
             phase_index_before_target = target_phase_index - 1
        elif phase_index_before_target >= target_phase_index:
            logging.warning(f"Log parsing resulted in phase_index_before_target ({phase_index_before_target}) >= target_phase_index ({target_phase_index}). Adjusting to {target_phase_index -1}. This might indicate a parsing logic edge case.")
            phase_index_before_target = target_phase_index -1
            
        logging.info(f"Loaded {len(historical_messages)} messages from log. Phase index before target set to: {phase_index_before_target}")
        # We return phase_index_before_target, and the ChatManager will use this as its current_phase_index,
        # then handle_next_command will increment it to target_phase_index.
        return historical_messages, phase_index_before_target, loaded_inter_phase_analysis

    def _set_phase_instructions(self):
        """Updates the instructions for both chat and reasoning assistants based on the current phase."""
        current_phase_name = "Unknown Phase"
        current_phase_type = None
        if self.current_phase_index < len(self.phase_config):
            current_phase_config = self.phase_config[self.current_phase_index]
            current_phase_name = current_phase_config['name']
            current_phase_type = current_phase_config.get('type')
        
        self.logger.info(f"Setting instructions for phase: {current_phase_name} (Type: {current_phase_type})")

        # Sanitize inter_phase_analysis to ensure it's a string
        inter_phase_analysis_text = self.current_inter_phase_analysis if isinstance(self.current_inter_phase_analysis, str) else ""
        if inter_phase_analysis_text: # Add newlines only if there's content
            inter_phase_analysis_text = f"\n\n{inter_phase_analysis_text}\n"

        # Update Chat Assistant Instructions
        # The chat_assistant is not actively involved in requirements_check phases in the new model.
        # Its instructions are set when a non-requirements_check phase begins.
        if current_phase_type != "requirements_check":
            chat_instructions = f'''{INTRODUCTION_TEXT}{inter_phase_analysis_text}

{self.current_questions_content}

{GENERATE_INSTRUCTIONS_CHAT_TEXT}'''
            try:
                client.beta.assistants.update(
                    assistant_id=self.chat_assistant.id,
                    instructions=chat_instructions
                )
                self.log_interaction('chat_instruction_update', chat_instructions, {
                    'assistant_id': self.chat_assistant.id,
                    'phase_name': current_phase_name,
                    'phase_index': self.current_phase_index
                })
                self.logger.debug(f"Chat assistant instructions updated for phase '{current_phase_name}'")
            except Exception as e:
                self.logger.error(f"Error updating chat assistant instructions: {str(e)}", exc_info=True)
        else:
            self.logger.debug(f"Chat assistant is dormant during requirements_check phase '{current_phase_name}'. No instruction update.")
        
        # Update Reasoning Assistant Instructions (only if not in requirements_check phase, as it's paused)
        if current_phase_type != "requirements_check":
            reasoning_instructions = f'''{INTRODUCTION_TEXT}

{TASK_DESCRIPTION_REASONING_TEXT}

{self.current_questions_content}

{GENERATE_INSTRUCTIONS_REASONING_TEXT}'''
            try:
                client.beta.assistants.update(
                    assistant_id=self.reasoning_assistant.id,
                    instructions=reasoning_instructions
                )
                self.log_interaction('reasoning_instruction_update', reasoning_instructions, {
                    'assistant_id': self.reasoning_assistant.id,
                    'phase_name': current_phase_name,
                    'phase_index': self.current_phase_index
                })
                self.logger.debug(f"Reasoning assistant instructions updated for phase '{current_phase_name}'")
            except Exception as e:
                self.logger.error(f"Error updating reasoning assistant instructions: {str(e)}", exc_info=True)
        else:
            self.logger.debug(f"Skipping reasoning assistant instruction update for requirements_check phase '{current_phase_name}'")

    def handle_next_command(self):
        """Handles the 'next' command to transition to the next phase."""
        self.logger.info("'next' command received. Attempting to transition phase.")
        self.log_interaction('phase_transition_attempt', f'User triggered \'next\'. Current phase index: {self.current_phase_index}', {
            'current_phase_index': self.current_phase_index,
            'current_phase_name': self.phase_config[self.current_phase_index]['name'] if self.current_phase_index < len(self.phase_config) else "N/A"
        })

        print("System: Let me think for a second about the conversation so far, so I can determine what we should talk about next.")
        # Short pause for effect, can be removed if not desired
        time.sleep(1) 

        next_phase_index = self.current_phase_index + 1

        if next_phase_index < len(self.phase_config):
            self.current_phase_index = next_phase_index
            current_phase_data = self.phase_config[self.current_phase_index]
            next_phase_name = current_phase_data['name']
            phase_type = current_phase_data.get("type")

            self.logger.info(f"Transitioning to phase: {next_phase_name} (Type: {phase_type}, Index: {self.current_phase_index})")
            # Initial system message for phase transition is now conditional
            # For requirements_check, the assessor will guide. For others, standard thinking message.
            if phase_type != "requirements_check":
                print(f"System: Let me think for a second about the conversation so far, so I can determine what we should talk about next.")
                time.sleep(1)
            print(f"Transitioning to phase: {next_phase_name}...")

            if phase_type == "requirements_check":
                self.current_questions_content = "" 
                self.current_inter_phase_analysis = ""
                self.current_requirements_assessment_text = "" # Clear any previous assessment text
                
                print(f"\nSystem: Entering '{next_phase_name}'. The Requirements Assessor will now take over.")
                
                requirements_file_path = current_phase_data.get("requirements_file")
                if not requirements_file_path:
                    self.logger.error(f"Requirements file not specified for phase: {next_phase_name}")
                    print("System: Error - Requirements file not configured for this phase. Cannot proceed.")
                    return # Cannot proceed with this phase

                requirements_text = self._load_file_content(requirements_file_path)
                if not requirements_text or "Error:" in requirements_text:
                    self.logger.error(f"Could not load requirements from {requirements_file_path} for phase: {next_phase_name}")
                    print(f"System: Error - Could not load requirements from {requirements_file_path}. Cannot proceed.")
                    return

                self.logger.info(f"Loaded requirements for phase '{next_phase_name}' from {requirements_file_path}")
                
                conversation_messages_for_assessor = list(client.beta.threads.messages.list(thread_id=self.thread.id))
                conversation_history_text_for_assessor = self.format_conversation(conversation_messages_for_assessor)

                initial_assessor_prompt = f"""You are now beginning a requirements review. 
The preceding conversation history is:
---
{conversation_history_text_for_assessor}
---

The requirements to assess are in the file: '{requirements_file_path}'. Their content is:
---
{requirements_text}
---

Please begin with Phase 1: Initial Assessment, as per your instructions. Present your assessment and then ask the user for feedback."""

                self.log_interaction('requirements_assessor_initial_prompt', initial_assessor_prompt, {'phase': next_phase_name})
                
                requirements_thread_id = None
                try:
                    requirements_thread = client.beta.threads.create()
                    requirements_thread_id = requirements_thread.id

                    client.beta.threads.messages.create(
                        thread_id=requirements_thread_id,
                        role="user",
                        content=initial_assessor_prompt
                    )

                    while self.running: # Main loop for interaction with Requirements Assessor
                        assessor_run = client.beta.threads.runs.create_and_poll(
                            thread_id=requirements_thread_id,
                            assistant_id=self.requirements_assessor_assistant.id
                        )

                        if assessor_run.status == 'completed':
                            assessor_messages = list(client.beta.threads.messages.list(thread_id=requirements_thread_id, limit=1))
                            if assessor_messages and assessor_messages[0].content:
                                assessor_response = assessor_messages[0].content[0].text.value
                                self.logger.info(f"Requirements Assessor response for {next_phase_name}: {assessor_response[:200]}...")
                                print(f"\nRequirements Assessor ({next_phase_name}):")
                                print(assessor_response)
                                self.log_interaction('requirements_assessor_response', assessor_response, {'phase': next_phase_name, 'thread_id': requirements_thread_id})

                                # Check if the assessor indicated completion
                                if "you can type 'next' to proceed" in assessor_response.lower():
                                    self.logger.info(f"Requirements Assessor indicated completion for phase {next_phase_name}.")
                                    break # Exit the while loop for assessor interaction
                            else:
                                self.logger.warning(f"Requirements Assessor run completed for {next_phase_name} but no message content found.")
                                print("System: The Requirements Assessor did not return a response. You may need to type 'next' or quit.")
                                break # Exit on error
                        elif assessor_run.status in ['failed', 'cancelled', 'expired']:
                            self.logger.error(f"Requirements Assessor run failed for {next_phase_name} with status: {assessor_run.status}")
                            print(f"System: Requirements Assessor run failed (status: {assessor_run.status}). You may need to type 'next' or quit.")
                            break # Exit on error
                        else:
                            self.logger.info(f"Requirements Assessor run status for {next_phase_name}: {assessor_run.status}. Waiting...")
                            # Potentially add a timeout or max retries here if polling gets stuck
                            time.sleep(5) # Wait before polling again if not completed
                            continue # Continue polling run status if still processing

                        # If the loop hasn't broken, it means assessor is waiting for user input
                        user_feedback = input(f"\nYou (Feedback for {next_phase_name}): ").strip()
                        self.log_interaction('user_feedback_for_requirements', user_feedback, {'phase': next_phase_name, 'thread_id': requirements_thread_id})
                        
                        if user_feedback.lower() == "quit": # Allow user to quit mid-requirements phase
                            self.logger.info("Quit command received during requirements phase.")
                            self.running = False
                            self.save_conversation_history()
                            break # Exit requirements interaction loop
                        if user_feedback.lower() == "next": # User trying to force next phase early
                            self.logger.info("'next' command received during requirements feedback. Assessor should guide completion.")
                            print("System: Please follow the Requirements Assessor's guidance. It will indicate when you can type 'next'.")
                            # We will resend this to the assessor so it can handle it.
                            # Or, we could choose to ignore it and reprompt user.
                            # For now, let's send it to the assessor.
                        
                        client.beta.threads.messages.create(
                            thread_id=requirements_thread_id,
                            role="user",
                            content=user_feedback
                        )
                        # Loop continues to get assessor's next response

                except Exception as e:
                    self.logger.error(f"Error during requirements assessment phase {next_phase_name}: {e}", exc_info=True)
                    print("System: An error occurred during the requirements assessment phase.")
                finally:
                    if requirements_thread_id:
                        try:
                            client.beta.threads.delete(requirements_thread_id)
                            self.logger.info(f"Deleted temporary requirements thread: {requirements_thread_id}")
                        except Exception as e:
                            self.logger.error(f"Error deleting requirements thread {requirements_thread_id}: {e}")
                
                # After the requirements phase loop (either completed or broke due to quit/error)
                # _set_phase_instructions() is NOT called here for the main chat assistant,
                # as the user is expected to type "next" to trigger the next standard phase transition.
                return # End handle_next_command for requirements_check phase
            
            # Standard phase transition (not requirements_check)
            next_phase_question_file = current_phase_data['question_file']
            self.current_questions_content = self._load_file_content(next_phase_question_file)
            self.current_inter_phase_analysis = ""  # Reset for the new phase

            if self.config_enable_inter_phase_reasoning: # Check the new config option
                self.logger.info("Performing inter-phase reasoning step.")
                print("\nSystem: Analyzing previous discussion to prepare for the new phase...\n")
                if not self.thread or not self.thread.id:
                    self.logger.error("Main conversation thread ID is not available for inter-phase reasoning context.")
                    self.current_inter_phase_analysis = "Error: Main conversation thread not found for context."
                else:
                    try:
                        messages = list(client.beta.threads.messages.list(thread_id=self.thread.id))
                        conversation_text = self.format_conversation(messages)

                        inter_phase_reasoning_prompt = f'''{INTRODUCTION_TEXT}
{TASK_DESCRIPTION_REASONING_TEXT}
                        ---
{self.current_questions_content}
---

Based on our conversation so far:
---
'{conversation_text}'
---

{GENERATE_INSTRUCTIONS_REASONING_TEXT}'''

                        temp_reasoning_thread = client.beta.threads.create()
                        client.beta.threads.messages.create(
                            thread_id=temp_reasoning_thread.id,
                            role="user",
                            content=inter_phase_reasoning_prompt
                        )
                        
                        inter_phase_run = client.beta.threads.runs.create_and_poll(
                            thread_id=temp_reasoning_thread.id,
                            assistant_id=self.reasoning_assistant.id
                        )

                        if inter_phase_run.status == 'completed':
                            reasoning_messages = list(client.beta.threads.messages.list(thread_id=temp_reasoning_thread.id))
                            if reasoning_messages and reasoning_messages[0].content:
                                self.current_inter_phase_analysis = reasoning_messages[0].content[0].text.value
                                self.logger.info(f"Inter-phase reasoning completed. Analysis: {self.current_inter_phase_analysis[:150]}...")
                                # Display the reasoning analysis to the user if reasoning is enabled
                                print("Inter-Phase Reasoning Analysis:")
                                print(self.current_inter_phase_analysis)
                                print("-" * 30 + "")
                                self.log_interaction('inter_phase_reasoning_result', self.current_inter_phase_analysis, {
                                    'phase_triggered_name': next_phase_name,
                                    'phase_triggered_index': self.current_phase_index
                                })
                            else:
                                self.logger.warning("Inter-phase reasoning run completed but no message content found.")
                                self.current_inter_phase_analysis = "Inter-phase analysis yielded no content."
                                print("System: Inter-phase analysis did not return specific insights.")
                        else:
                            self.logger.error(f"Inter-phase reasoning run failed with status: {inter_phase_run.status}")
                            self.current_inter_phase_analysis = f"Inter-phase analysis failed (status: {inter_phase_run.status})."
                            print(f"System: Inter-phase analysis could not be completed (status: {inter_phase_run.status}).")
                        
                        client.beta.threads.delete(temp_reasoning_thread.id)
                    except Exception as e:
                        self.logger.error(f"Error during inter-phase reasoning: {e}", exc_info=True)
                        self.current_inter_phase_analysis = "An error occurred during inter-phase analysis."
                        print("System: An error occurred during inter-phase analysis.")
            else:
                self.logger.info("Inter-phase reasoning is disabled. Skipping this step.")
                print("\nSystem: Inter-phase reasoning is disabled. Proceeding directly to the next phase questions.\n")
            
            self._set_phase_instructions()
            
            # Prompt the assistant to generate the first question of the new phase
            prompt_for_next_question = "please proceed by generating the next question"
            self.log_interaction('system_prompt_for_next_question', prompt_for_next_question, {'phase': next_phase_name})

            client.beta.threads.messages.create(
                thread_id=self.thread.id,
                role="user", # Sending as 'user' to elicit a direct response from the assistant
                content=prompt_for_next_question
            )

            self.logger.info(f"Sent prompt '{prompt_for_next_question}' to assistant for phase '{next_phase_name}'")
            print(f"System: Asking the assistant to prepare the first question for '{next_phase_name}'...")

            run = client.beta.threads.runs.create_and_poll(
                thread_id=self.thread.id,
                assistant_id=self.chat_assistant.id
            )

            if run.status == 'completed':
                messages = list(client.beta.threads.messages.list(thread_id=self.thread.id, limit=1)) # Get the newest message
                if messages and messages[0].role == "assistant" and messages[0].content:
                    assistant_response = messages[0].content[0].text.value
                    
                    print("Assistant:") # Consistent formatting from chat_loop
                    print(assistant_response)
                    
                    self.log_interaction('assistant_response', assistant_response, {
                        'run_id': run.id,
                        'thread_id': self.thread.id,
                        'triggered_by': 'handle_next_command_new_phase_question',
                        'phase': next_phase_name
                    })
                else:
                    self.logger.error("Failed to get assistant's first question for the new phase after prompting.")
                    print("Assistant: I'm having a bit of trouble starting the new phase with a question. Please type your query or try 'next' again if appropriate.")
            else:
                self.logger.error(f"Run to get first question for new phase failed with status: {run.status}")
                print(f"Assistant: I couldn't prepare the next question (run status: {run.status}). Please try typing 'next' again or ask something else.")

        else:
            self.logger.info("All phases completed.")
            print("\nAll phases have been completed. Thank you for your input!")
            self.running = False # Stop the chat after all phases
            self.save_conversation_history()
            # No further instruction setting needed here.

def main():
    # Basic logging setup
    if not CONFIG["ENABLE_CONSOLE_LOGGING"]:
        # Disable all console logging
        logging.basicConfig(level=logging.INFO, 
                          format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                          handlers=[logging.FileHandler(f'logs/chat_system_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log', encoding='utf-8')])
    else:
        # Enable console logging
        logging.basicConfig(level=logging.INFO, 
                          format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # Setup: Create Vector Store and Upload Files (once)
    vector_store = client.beta.vector_stores.create(name="Energy Flexibility Knowledge")
    file_paths = [CONFIG["KNOWLEDGE_FILE_PATH"]] # Use path from config
    
    # Check if files exist before attempting to open
    valid_file_paths = [fp for fp in file_paths if os.path.exists(fp)]
    if not valid_file_paths and file_paths:
        logging.error(f"Knowledge file not found at {file_paths[0]}. Proceeding without it.")
    
    if valid_file_paths:
        file_streams = [open(path, "rb") for path in valid_file_paths]
        try:
            file_batch = client.beta.vector_stores.file_batches.upload_and_poll(
                vector_store_id=vector_store.id, files=file_streams
            )
            logging.info(f"File batch status: {file_batch.status}")
            # Ensure to close file streams
            for fs in file_streams:
                fs.close()
        except Exception as e:
            logging.error(f"Error uploading files to vector store: {e}")
            for fs in file_streams: # Ensure closure even on error
                fs.close()
    
    # Load initial questions for the very first phase
    initial_questions = ""
    if CONFIG["PHASE_CONFIG"]:
        initial_questions = _load_file_content_global(CONFIG["PHASE_CONFIG"][0]["question_file"])
    else:
        logging.error("PHASE_CONFIG is empty. Cannot load initial questions for assistants.")
        # Potentially exit or use default fallback questions

    chat_assistant, reasoning_assistant, requirements_assessor_assistant = create_assistants(initial_questions, vector_store.id)
    
    # Start chat manager with configuration from CONFIG
    chat_manager = ChatManager(
        chat_assistant, 
        reasoning_assistant, 
        requirements_assessor_assistant,
        CONFIG["PHASE_CONFIG"], 
        test_mode=CONFIG["TEST_MODE"], 
        reasoning_enabled=CONFIG["REASONING_ENABLED"],
        enable_inter_phase_reasoning=CONFIG["ENABLE_INTER_PHASE_REASONING"],
        load_log_path=CONFIG["LOAD_LOG_PATH"],
        target_phase_index_to_load=CONFIG["TARGET_PHASE_IDX"]
    )
    chat_manager.start_chat()

if __name__ == "__main__":
    # Basic logging setup
    if not CONFIG["ENABLE_CONSOLE_LOGGING"]:
        # Disable all console logging
        logging.basicConfig(level=logging.INFO, 
                          format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                          handlers=[logging.FileHandler(f'logs/chat_system_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log', encoding='utf-8')])
    else:
        # Enable console logging
        logging.basicConfig(level=logging.INFO, 
                          format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    main()