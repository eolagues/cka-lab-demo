# CKA Practice Lab - Demo

A hands-on lab on Cisco dCloud that looks and works like the **CKA (Certified Kubernetes Administrator)** exam: the question on the left, a real terminal on the right, and an automatic check of your work.

This demo has **5 questions**, and each one runs on its own Kubernetes cluster. Everything happens in the browser.

<img src="docs/images/terminal.png" alt="The simulator" width="620">

**Read it as a website, with an index and a search box:** https://eolagues.github.io/cka-lab-demo/

## Quick start

1. Start the dCloud session and connect with **Cisco Secure Client**. See [Access the lab](docs/01-access.md).
2. Open the simulator with **one** of these addresses. Both open the same lab.

    HTTPS (the browser shows a certificate warning the first time):

    ```text
    https://198.18.130.10
    ```

    HTTP (no warning):

    ```text
    http://198.18.130.10
    ```

3. Press ▶ next to the clock and solve the questions.
4. Click **Answer sheet**, at the top of the simulator, to check your work.

> **Note:** these addresses only work while the dCloud session is running **and** the VPN is connected.

## What is in this guide

| Section | What you will find |
|---|---|
| [1. Access the lab](docs/01-access.md) | dCloud session, VPN and how to open the lab |
| [2. The simulator](docs/02-simulator.md) | Every part of the exam screen |
| [3. Work on a question](docs/03-question.md) | Connect to the server, flag, move between questions |
| [4. The right side tabs](docs/04-tabs.md) | Terminal, Docs, Solution and Notes |
| [5. Check your answers](docs/05-check.md) | One question or all of them |
| [6. Reset a question](docs/06-reset.md) | Start a question again |
| [Topology](docs/07-topology.md) | What you see in dCloud, servers and users |
| [Check the lab is ready](docs/08-health.md) | The health page of the servers and clusters |
| [Troubleshooting](docs/09-troubleshooting.md) | What to do if something does not work |

Do you prefer a document? [Download this guide as a PDF](docs/cka-lab-demo.pdf).
