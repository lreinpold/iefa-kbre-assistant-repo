# Review: Fragen mit "per Subsystem / per Resource"-Hinweisen

**Anleitung**: Bitte trage in der Spalte "Entscheidung" ein, wie mit der jeweiligen Frage im neuen Single-System-Workflow umgegangen werden soll.  
Mögliche Optionen (oder eigene Formulierung):
- **nur System** = Frage bezieht sich nur auf das eine identifizierte System/Subsystem
- **System + Speicher** = Frage muss für das System UND ggf. vorhandene Speichersysteme beantwortet werden
- **System + Speicher + Erzeugung** = Frage muss für das System, Speicher und Eigenerzeugung beantwortet werden
- **system-wide** = Frage bezieht sich auf das Gesamtsystem (nicht per Ressource)
- **entfällt** = Frage wird im neuen Workflow nicht mehr benötigt
- **beibehalten** = Hinweis bleibt wie er ist

---

## 1. Questions_Constraints.txt

Aktueller Hinweis bei 5 von 7 Fragen: *"Must be answered for every subsystem including storage systems that has been identified as relevant in previous steps"*

| Nr  | Frage (Original)                                                                                                                                                                                                              | Aktueller Hinweis                                                  | Entscheidung |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ | ------------ |
| C1  | Are there technical, organizational, or contractual constraints that limit shifting operation/energy consumption in time (e.g., fixed delivery windows, staffing constraints, minimum run-times, mandatory warm-up/cool-down)? | Must be answered for every subsystem including storage systems      |      nur für das eine betrachtete system        |
| C2  | Are there any constraints, dependencies or restrictions regarding the incoming raw-materials or intermediate products or regarding the supply of downstream processes?                                                         | Must be answered for every subsystem including storage systems      |      nur für das eine betrachtete system         |
| C3  | Are there any critical quantities that must be maintained within a certain interval to ensure safe and reliable operation?                                                                                                     | Kein per-Subsystem-Hinweis (aber betrifft potenziell alle)         |         nur für das eine betrachtete system      |
| C4  | Does the quality of the incoming raw-materials or intermediate products impact the energy consumption of the resources?                                                                                                        | must be answered for every subsystem including storage systems      |          nur für das eine betrachtete system     |
| C5  | Do ambient conditions impact the energy conversion, productivity or utility of the resources?                                                                                                                                  | Kein per-Subsystem-Hinweis                                         |       nur für das eine betrachtete system        |
| C6  | Are there other physical quantities, that have not been captured, that you deem relevant for energy flexible operation?                                                                                                        | must be answered for every subsystem including storage systems      |         für das betrachtete system und speicher      |
| C7  | How would you rate the predictability of the operation of the resources? Is the energy consumption and the production rate stable and predictable?                                                                              | must be answered for every subsystem including storage systems      |        nur für das eine betrachtete system       |

---

## 2. Questions_Sensors.txt

Aktueller Hinweis im Header: *"IMPORTANT: all questions must be answered for every individual resource (subsystems, storage systems, etc.!!)"*

| Nr   | Frage (Original)                                                                                    | Entscheidung |
| ---- | --------------------------------------------------------------------------------------------------- | ------------ |
| SE1  | Is the energy flow into and out of flexible ressources currently measured?                           |        nur für das eine betrachtete system       |
| SE2  | Can the state of charge of storage ressources be measured?                                           |          nur für ggf. vorhandene Speichersysteme    |
| SE3  | Is the State of Charge of the respective storage system currently measured?                          |      doppelung mit SE2? nochmal betrachten / diskutieren        |
| SE4  | Is the internal energy generation currently measured?                                                |      nur wenn intern energie erzeugt wird        |
| SE5  | Is the flow of materials and products into and out of flexible ressources currently measured?        |       nur für das eine betrachtete system        |
| SE6  | Is the flow waste materials currently measured?                                                      |       nur für das eine betrachtete system        |
| SE7  | Are the critical quantities currently measured?                                                      |      nur für das eine betrachtete system         |
| SE8  | Is the state of the power grid, e.g., the grid frequency or voltage currently measured?             |     nur relevant wenn netzdienstleistungen erbracht werden (bitte ergänzen)         |
| SE9  | Is the quality of the incoming raw-materials or intermediate products currently measured?            |        nur für das eine betrachtete system       |
| SE10 | Are relevant ambient conditions currently measured?                                                  |      nur einmalig für alle systeme gesamt fragen (speicher und betrachtetes system und ggf. energieerzeugungsanlagen)        |

---

## 3. Questions_Control.txt

Aktueller Hinweis im Header: *"IMPORTANT: all questions must be answered for every individual resource (subsystems, storage systems, etc.!!)"*

| Nr  | Frage (Original)                                                                                                                                                | Entscheidung |
| --- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| CO1 | Does the control program enable access to sensor readings for higher-level IT-components (e.g., via an OPC-UA server)?                                          |       nur für das eine betrachtete system        |
| CO2 | Does the control program enable the reception of set-points/commands from higher-level IT-components (e.g., via an OPC-UA server)?                               |           nur für das eine betrachtete system    |
| CO3 | Are the relevant actuators controlled automatically by the control system or are there actuators that need to be controlled manually?                            |       nur für das eine betrachtete system        |
| CO4 | Do you have access to the code of the control program, or is the control program provided by a third party and locked against modifications?                    |         nur für das eine betrachtete system      |
| CO5 | (Only relevant for third-party-provided control programs) Do you provide any set-points to the control program that potentially affect the energy consumption?   |        nur für das eine betrachtete system       |
| CO6 | Would you rather describe the control program as feed-forward or feedback?                                                                                      |         nur für das eine betrachtete system      |
| CO7 | (Only relevant for feedback control) Is the machine's control loop part of a cascade control system?                                                            |        nur für das eine betrachtete system       |
| CO8 | (Only relevant for feedback control) Can the set point be adjusted to reliably control the energy consumption of the machine?                                    |        nur für das eine betrachtete system       |
| CO9 | (Only relevant for feed-forward control) Can the energy demand be predicted reliably based on the operational state?                                             |       nur für das eine betrachtete system        |
| C10 | Bestehen jegliche der oben genannten Einschränkungen für vorhandene Speichersysteme (nur wenn Speichersysteme vorhanden)                |       nur einmalig am Ende     |

---

## 4. Questions_Forecast.txt

Aktueller Hinweis im Header: *"IMPORTANT: all questions must be answered for every individual resource (subsystems, storage systems, etc.!!)"* --> Hinweis entfernen!

| Nr | Frage (Original)                                                                                                                                                                        | Entscheidung |
| -- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| F1 | (Only relevant for proactive load-related use cases) Are energy load forecasts currently generated for this resource? How precise?                                                       |              |
| F2 | (Only relevant for self-generating resources) Are forecasts of the energy generation from variable renewable energy resources currently available? How precise?                           |              |
| F3 | (Only relevant for participation in energy/balancing markets or variable energy rates) Are forecasts of energy prices currently available? How precise?                                   |              |
| F4 | (Only relevant for resources with downstream logistic dependencies) Are forecasts of required production volumes currently available? How precise?                                        |              |
| F5 | (Only relevant for resources with upstream logistic dependencies) Are forecasts of incoming material flows currently available? How precise?                                              |              |
| F6 | (Only relevant for temperature-dependent resources) Are forecasts of ambient and weather conditions currently utilized? How precise?                                                      |              |
| F7 | (Only relevant for resources affected by variable qualities of incoming materials) Are forecasts of physical qualities of incoming materials currently available? How precise?             |              |

---

## 5. Questions_Actuators.txt

Aktueller Hinweis im Header: *"IMPORTANT: questions should be answered for every individual resource that is relevant for energy flexible operation"* --> Hinweis entfernen

| Nr | Frage (Original)                                                                                                                                                                    | Entscheidung |
| -- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| A1 | (Only relevant for high precision use cases) Are the actuators continuously controllable (rather than only discretely controllable / on-off / stepwise)?                             |              |
| A2 | (Assistant note: If "partially"/"it depends" -> discuss suitability re response time, ramp rate, positioning accuracy, constraints preventing precise tracking of operating plans.)  |              |

---

## 6. Questions_Analytics.txt

Aktueller Hinweis im Header der ersten 7 Fragen: *"IMPORTANT: questions should be answered for every individual resource that is relevant for energy flexible operation"*  -> Hinweis entfernen bitte -> [TODO] Fragen hinzufügen explizit für ggf. vorhandene Speichersysteme
Die letzten 6 Fragen (KPIs) sind bereits als "system-wide" markiert.

### Per-Resource Fragen:

| Nr  | Frage (Original)                                                                                                                                       | Entscheidung |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------ |
| AN1 | (Only relevant for proactive approaches) Do you compare planned and measured energy consumption of this resource?                                       |              |
| AN2 | (Only relevant for proactive approaches and self-generating resources) Do you compare planned and measured energy generation of this resource?           |              |
| AN3 | (Only relevant for proactive approaches and resources producing goods) Do you compare planned and measured production volume of this resource?           |              |
| AN4 | (Only relevant for proactive approaches and resources where process quality indicators apply) Do you compare planned and measured process quality?       |              |
| AN5 | (Only relevant for proactive approaches) Do you automatically detect deviations between operating plans and actual measurements for this resource?       |              |
| AN6 | (Only relevant for proactive approaches) If deviations are detected, is the operator notified?                                                          |              |
| AN7 | (Only relevant for proactive approaches and high-precision use cases) Are these analytics performed in real time?                                        |              |

### System-wide Fragen (nicht betroffen, nur zur Vollständigkeit):

| Nr   | Frage (Original)                                                                                                                  | Status              |
| ---- | --------------------------------------------------------------------------------------------------------------------------------- | ------------------- |
| AN8  | Do you quantify the financial benefits of energy-flexible operation compared to conventional operation?                            | bereits system-wide |
| AN9  | Do you quantify energy costs during energy-flexible operation?                                                                     | bereits system-wide |
| AN10 | Do you quantify achieved production volume during energy-flexible operation?                                                       | bereits system-wide |
| AN11 | Do you quantify other cost factors affected by energy-flexible operation?                                                          | bereits system-wide |
| AN12 | Do you quantify ecological benefits of energy-flexible operation?                                                                  | bereits system-wide |
| AN13 | (Only relevant if several alternative operating plans are created) Do you compare alternative operating plans regarding KPIs?       | bereits system-wide |

---

## 7. Questions_DataStorage.txt

Aktueller Hinweis im Header: *"IMPORTANT: questions should be answered for every individual resource that is relevant for energy flexible operation"* -> hinweis bitte entfernen -> Stattdessen darauf hinweisen, dass Fragen auf betrachtetes System und ggf. vorhandene SPeicher und Energieerzeugungssysteme abzielen

| Nr  | Frage (Original)                                                                                                                                                                 | Entscheidung |
| --- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| DS1 | (Only relevant for proactive approaches) Do you store data relevant for development/evaluation of planning models for this resource?                                              |              |
| DS2 | (Only relevant for proactive approaches) Do you store data required for operational planning for this resource?                                                                   |              |
| DS3 | Do you store data relevant for engineering and execution of control programs for this resource?                                                                                   |              |
| DS4 | Do you store data relevant for evaluation of energy-flexible operating strategies for this resource?                                                                              |              |

---

## 8. Questions_PlanningModel.txt

Aktueller Hinweis im Header der ersten 15 Fragen: *"IMPORTANT: questions should be answered for every individual resource that is relevant for energy flexible operation"*  --> hinweis bitte entfernen (!) --> [TODO] Fragen explizit für Speichersysteme
Die Kostenfragen (ab Frage 16) sind markiert als: *"can be per resource or system-wide depending on planning"*

### Per-Resource Fragen:

| Nr   | Frage (Original)                                                                                                                                                  | Entscheidung |
| ---- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ |
| PM1  | Do you have a planning model for operational / production planning for this resource?                                                                              |              |
| PM2  | (quality indicators relevant) Does the planning model capture relationship between process quality indicators and energy consumption rate?                          |              |
| PM3  | (resource produces goods) Does the planning model capture relationship between production rate and energy consumption rate?                                         |              |
| PM4  | (resource generates energy) Does the planning model capture relationship between energy generation rate and energy consumption rate?                                |              |
| PM5  | (external factors impact resource) Does the planning logic/model capture impact of external factors on utility/behavior?                                           |              |
| PM6  | (discrete operational states exist) Does the planning model include discrete operational states?                                                                   |              |
| PM7  | (discrete operational states exist) Does the planning model include permissible sequences of operational states?                                                   |              |
| PM8  | (discrete operational states exist) Does the planning model include conditions for transitions between operational states?                                         |              |
| PM9  | (discrete operational states exist) Does the planning model include permissible max/min durations of operational states?                                           |              |
| PM10 | (utility depends on operating temperature) Does the planning model include thermal dynamics?                                                                       |              |
| PM11 | (storage resources or resources with relevant storage) Does the planning model include state of charge or filling level?                                           |              |
| PM12 | (logistic dependencies exist) Does the planning model include dependencies to other resources?                                                                     |              |
| PM13 | (greenhouse gas emissions explicit goal) Does the planning model include greenhouse gas emissions throughout the planning horizon?                                  |              |
| PM14 | (purpose is to produce goods) Does the planning model include production volume throughout the planning horizon?                                                   |              |
| PM15 | Does the planning model include operational boundaries (min/max operating points, min/max charge levels)?                                                          |              |

### Kostenfragen (per resource ODER system-wide) -> bitte hinweis entfernen:

| Nr   | Frage (Original)                                                                                              | Aktueller Hinweis            | Entscheidung |
| ---- | ------------------------------------------------------------------------------------------------------------- | ---------------------------- | ------------ |
| PM16 | Does the planning model consider variable cost factors?                                                        | can be per resource or system-wide |              |
| PM17 | Does the planning model consider logistics costs (e.g., waste disposal)?                                       | can be per resource or system-wide |              |
| PM18 | Does the planning model consider revenue from flexibility-related services?                                     | can be per resource or system-wide |              |
| PM19 | Does the planning model consider capacity charges?                                                             | can be per resource or system-wide |              |
| PM20 | Does the planning model consider salary costs?                                                                 | can be per resource or system-wide |              |
| PM21 | Does the planning model consider emissions costs?                                                              | can be per resource or system-wide |              |
| PM22 | Does the planning model consider costs for other production media?                                             | can be per resource or system-wide |              |
| PM23 | Does the planning model consider costs for raw materials and intermediate products?                             | can be per resource or system-wide |              |
| PM24 | Does the planning model consider costs for various energy carriers?                                             | can be per resource or system-wide |              |
| PM25 | Does the planning model consider maintenance costs and potential increases due to more frequent ramping?        | can be per resource or system-wide |              |
| PM26 | Do you include capital costs in the planning model?                                                            | can be per resource or system-wide |              |

---

## 9. Questions_Execution.txt

Kein Header-Hinweis "per Subsystem", aber zwei Stellen erwähnen "every relevant resource":

| Nr | Frage / Stelle (Original)                                                                                                                                                                                                    | Aktueller Hinweis                             | Entscheidung |
| -- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | ------------ |
| E1 | Do you generate control commands that execute operating plans and/or flexibility calls in real resources? These commands must control every relevant resource such that the resource operation conforms to the operating plan. | "must control every relevant resource"         |      kann so bleiben        |
| E2 | (Assistant note) Whether control commands are generated centrally or distributed across components is a design decision. The key requirement is that commands are generated for every relevant resource.                       | "commands are generated for every relevant resource" |      kann so bleiben        |

---

## 10. Questions_Simulation.txt

Kein Header-Hinweis "per Subsystem", aber eine Frage erwähnt "for every resource":

| Nr  | Frage (Original)                                                                                                                                                                | Aktueller Hinweis                                       | Entscheidung |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------ |
| SI1 | Do you use simulations to evaluate different paths of action before deploying an operating plan? If so, do models exist for every resource or only specific resources? Which?    | "do models exist for every resource or only specific"   |    spezifizieren: Schließen Modelle das system selbst, sowie speicher und erzeugungsanlagen ein?          |
| SI2 | Do you have simulation models of relevant resources for development of flexible operation strategies?                                                                            | "System-wide" (nicht per-resource)                      |              |
| SI3 | Do you use simulations to improve understanding of processes and resource behavior?                                                                                              | "System-wide" (nicht per-resource)                      |              |
