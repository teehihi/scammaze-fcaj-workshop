---
title: "Week 8 Worklog"
weight: 8
chapter: false
pre: " <b> 1.8. </b> "
---

**Date range:** 16–22 November 2026. Daily Worklog records activities from 16 to 20 November.

## Weekly objectives

- Identify the problem of increasingly sophisticated online scams and the need for an interactive cybersecurity awareness experience.
- Initiate SCAMMAZE and define its concept as a browser-based 3D scam investigation game.
- Analyze functional and non-functional requirements, including gameplay mechanics, narrative structure, user interaction, and learning objectives.
- Research and select suitable technologies for the frontend, 3D environment, and game development architecture.
- Establish the project repository, development environment, and initial source code structure.
- Design the first chapter's storyline, characters, investigation flow, and branching decision structure.
- Develop the foundational gameplay architecture, including player interactions, objectives, evidence collection, and narrative progression.
- Design deterministic game logic to evaluate player decisions and connect investigation outcomes with different endings.
- Integrate the initial gameplay components and perform preliminary functionality checks.

## Daily worklog

{{< worklog-table >}}

{{< worklog-entry day="Day 1" date="16 November 2026" >}}

- Project Ideation & Requirement Analysis – Identify the problem of online scams, define SCAMMAZE's concept and target audience, establish the project's objectives, and analyze the core gameplay requirements for an interactive scam investigation experience.

**References**  Project Proposal, Product Requirements

{{< /worklog-entry >}}

{{< worklog-entry day="Day 2" date="17 November 2026" >}}

- System Architecture & Development Environment Setup – Research and select the development technologies, establish the project repository and development environment, configure the monorepo structure, and define the initial architecture for the landing page and game application.

**References**  [GitHub Documentation](https://docs.github.com/en/get-started) · [React Documentation](https://react.dev/) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 3" date="18 November 2026" >}}

- 3D Game Environment & Core Gameplay Design – Define the first-person gameplay experience, design the initial game environment, identify interactive objects, and establish the player interaction flow for exploring the environment and investigating suspicious activities.

**References**  [React Three Fiber Documentation](https://r3f.docs.pmnd.rs/getting-started/introduction) · [Three.js Documentation](https://threejs.org/docs/) · [Game Programming Patterns](https://gameprogrammingpatterns.com/)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 4" date="19 November 2026" >}}

- Narrative System & Investigation Logic Development – Design the first chapter's storyline, dialogue structure, investigation objectives, evidence system, and branching decisions. Develop the foundational deterministic game logic to manage narrative progression and player choices.

**References**  [Narrative Design](https://gamedesignskills.com/game-design/narrative-design/) · [Gameplay Architecture](https://gameprogrammingpatterns.com/architecture-performance-and-games.html) · [TypeScript Documentation](https://www.typescriptlang.org/docs/)

{{< /worklog-entry >}}

{{< worklog-entry day="Day 5" date="20 November 2026" >}}

- Gameplay Integration, Testing & Documentation – Integrate the initial game modules, review the narrative and decision flow, perform preliminary functionality and type checks, identify implementation issues, and document the development progress and next steps.

**References**  [Project Repository](https://github.com/teehihi/scam-maze) · [Testing Documentation](https://www.geeksforgeeks.org/software-testing/testing-documentation-software-engineering/)

{{< /worklog-entry >}}

{{< /worklog-table >}}

## Weekly outcomes

- Successfully initiated SCAMMAZE as a new project, defining its concept as an interactive 3D game that raises awareness of online scams through investigation and decision-making.
- Established the initial project architecture and development environment using a pnpm monorepo structure, with React, TypeScript, Vite, and Tailwind CSS for the application foundation.
- Selected Three.js, React Three Fiber, and Drei as the core technologies for developing the browser-based 3D game environment.
- Defined the first-person gameplay direction, focusing on environmental exploration, device interactions, evidence investigation, and narrative-driven progression.
- Designed the initial storyline, Chapter 1: The Urgent Call – The False Victory, around a multi-layered scam involving suspicious calls and a seemingly legitimate security notification.
- Established the foundational narrative structure, including investigation objectives, dialogue sequences, evidence records, warning signs, deductions, and branching player decisions.
- Defined multiple possible gameplay outcomes based on the player's investigation and decisions, establishing the foundation for a deterministic narrative progression system.
- Completed the initial integration and review of the project structure, identifying implementation requirements and further development tasks for the next week

## Journal figures

{{< figure src="images/worklog/figure-2-37.webp" alt="Technologies and libraries used in SCAMMAZE." caption="Figure 2.37. Technologies and libraries used in SCAMMAZE." >}}

{{< figure src="images/worklog/figure-2-38.webp" alt="The SCAMMAZE source repository on GitHub." caption="Figure 2.38. The SCAMMAZE source repository on GitHub." >}}

{{< figure src="images/worklog/figure-2-39.webp" alt="The SCAMMAZE landing page." caption="Figure 2.39. The SCAMMAZE landing page." >}}

{{< figure src="images/worklog/figure-2-40.webp" alt="The SCAMMAZE main game menu." caption="Figure 2.40. The SCAMMAZE main game menu." >}}

{{< figure src="images/worklog/figure-2-41.webp" alt="The game’s display and audio settings." caption="Figure 2.41. The game’s display and audio settings." >}}

{{< figure src="images/worklog/figure-2-42.webp" alt="The opening street scene in SCAMMAZE." caption="Figure 2.42. The opening street scene in SCAMMAZE." >}}

{{< figure src="images/worklog/figure-2-43.webp" alt="Source configuration for the planned Chapter 1 scenario." caption="Figure 2.43. Source configuration for the planned Chapter 1 scenario." >}}

{{< figure src="images/worklog/figure-2-44.webp" alt="Terminal output from the SCAMMAZE source checks and test run." caption="Figure 2.44. Terminal output from the SCAMMAZE source checks and test run." >}}

## Source records

Daily Worklog and the internship journal.

[SCAMMAZE source repository](https://github.com/teehihi/scam-maze)

- [17 November · Prologue guidance from the stairs to the room](https://github.com/teehihi/scam-maze/commit/23c7c69dd8deace859baa073dd1517068dd69021)
- [20 November · End-to-end test for the bus ride](https://github.com/teehihi/scam-maze/commit/bd1e84333291f65ba34ddf9688c0874dc8c92787)
