# Architecture Communication Canvas for {System Name}

- 🟩 Requirements: What should the system do?
- 🟦 Solution: How is it done? How does it work?
- 🟥 What are known problems and risks?

Contents:

- [🟩 Value Proposition](#-value-proposition)
- [🟩 Key Stakeholder](#-key-stakeholder)
- [🟩 Core Functions](#-core-functions)
- [🟩 Quality Requirements](#-quality-requirements)
- [🟩 Business Context](#-business-context)
- [🟦 Core Decisions - Good or Bad](#-core-decisions---good-or-bad)
- [🟦 Components / Modules](#-components--modules)
- [🟦 Technologies](#-technologies)
- [🟥 Risks and Missing Information](#-risks-and-missing-information)

## 🟩 Value Proposition

> Answer at least one of the following questions:
>
> - What are the systems’ major objectives?
> - What value does the system deliver to the customer?
> - What are the major business goals of the system?
> - Why is the system built and operated?
> - What is its core responsibility?
>
> **Format:** unordered list or paragraphs

## 🟩 Key Stakeholder

> Identify the most important stakeholders of the system:
>
> - For whom are we creating value?
> - Who is paying for development?
> - Who is paying for operations?
> - Who are our most important customers?
> - Who are our most important contributors?
>
> **Format:** unordered list or paragraphs

## 🟩 Core Functions

> - What are the most important functions, features or use-cases of the system?
> - What activities or processes does it offer?
> - What is the major use-case?
> - Which of the functions generates high value for stakeholders?
> - Which functions are risky, dangerous or critical?
>
> **Format:** unordered list or paragraphs

## 🟩 Quality Requirements

> What are the important quality goals and requirements, like speed,
> scalability, reliability, usability, security, safety, capacity or similar.
>
> See the companion [site on quality](https://quality.arc42.org/), where you
> find detailed descriptions of more than 130 quality attributes, plus numerous
> examples of specific quality requirements.
>
> **Format:** unordered list or paragraphs

## 🟩 Business Context

> Which external systems, interfaces or neighbouring systems…
>
> - are the most important data sources?
> - are the most important data sinks?
> - determine our reliability, availability, performance or other critical
>   quality requirements?
> - are highly volatile or risky?
> - have high operational cost (e.g. pay-per-use)?
> - are difficult to implement, operate or monitor?
>
> **Format:** Image generated from PlantUML C4 system context diagram
>
> Example:
>
> ```plantuml
> @startuml business-context
> !include <C4/C4_Context>
>
> LAYOUT_LANDSCAPE()
> title "System Context diagram for Example"
>
> Person(roleA, "Role A", "Description")
> System(systemA, "{System Name}", "Description")
> SystemDb(dbA, "Database A", "Description")
>
> Rel(roleA, systemA, "uses")
> Rel(systemA, dbA, "accesses")
>
> SHOW_LEGEND()
> @enduml
> ```

<!-- image source: images/business-context.puml -->

![Business context](images/business-context.png)

## 🟦 Core Decisions - Good or Bad

> Which decisions…
>
> - lead to the current state of the system?
> - are you especially proud of?
> - turned out to be dubious, wrong or painful?
> - can’t you understand from today’s perspective?
>
> **Format:** unordered list or paragraphs

## 🟦 Components / Modules

> What are the major building blocks of the system (e.g. modules, subsystems,
> packages, components, services)?
>
> **Format:** Image generated from PlantUML C4 container diagram or component
> diagram
>
> Example:
>
> ```plantuml
> @startuml components
> !include <C4/C4_Container>
>
> LAYOUT_LANDSCAPE()
> title "Container diagram for Example"
>
> Person(personA, "Person A", "Description")
>
> System_Boundary(systemA, "{System Name}") {
>   Container(frontend, "Frontend", "React, TypeScript", "Description")
>   Container(backend, "Backend", "Spring, Java", "Description")
>   ContainerDb(dbA, "Database A", "PostgreSQL", "Description")
>
>   Rel(frontend, backend, "uses", "HTTP", "Description")
>   Rel(backend, dbA, "accesses", "SQL", "Description")
> }
>
> Rel(personA, frontend, "uses")
>
> SHOW_LEGEND()
> @enduml
> ```

<!-- image source: images/components.puml -->

![Components](images/components.png)

## 🟦 Technologies

> What are the most important technologies used for development and operation of
> the system?
>
> For example:
>
> - programming languages and technologies
> - frameworks (like SpringBoot, .NET, Flask, Django)
> - database or middleware
> - technical infrastructure like physical hardware, server, datacenter, cloud
>   provider, hyperscaler or similar
> - operating technologies and environment
> - monitoring and administration technologies and environment
>
> See the companion [Technology Stack Canvas](https://techstackcanvas.io/).
>
> **Format:** unordered list or paragraphs

## 🟥 Risks and Missing Information

> - What are known problems?
> - Which parts of the system are known to cause problems during implementation,
>   test or operation?
> - Which processes (requirements, architecture/implementation, test, rollout,
>   administration, operation) cause problems?
> - What hinders development or value-generation?
> - What would you like to know about the system, but cannot currently find out?
> - What is hindering the team from delivering better value faster?
>
> **Format:** unordered list or paragraphs

---

Software Architecture Canvas, © 2023 by Gernot Starke, Patrick Roos and arc42
Contributors is licensed under Attribution-ShareAlike 4.0 International.
[https://canvas.arc42.org](https://canvas.arc42.org)
