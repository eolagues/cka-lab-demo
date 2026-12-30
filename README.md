# CKA Practice Lab - Demo

A hands-on lab on Cisco dCloud that looks and works like the **CKA (Certified Kubernetes Administrator)** exam: the question on the left, a real terminal on the right, and an automatic check of your work.

This demo has **5 questions**, and each one runs on its own Kubernetes cluster. Everything happens in the browser.

![The simulator](docs/images/terminal.png)

**Read it as a website, with an index and a search box:** https://eolagues.github.io/cka-lab-demo/

## Quick start

1. Start the dCloud session and connect with **Cisco Secure Client**. See [Access the lab](docs/01-access.md).
2. Open the simulator:

    ```text
    https://198.18.130.10
    ```

3. Open the health page and confirm that everything is green:

    ```text
    https://198.18.130.10/estado.html
    ```

4. Press ▶ next to the clock, solve the questions, and check them in the answer sheet:

    ```text
    https://198.18.130.10/hoja.html
    ```

> **Note:** these addresses only work while the dCloud session is running **and** the VPN is connected.

## What is in this guide

| Section | What you will find |
|---|---|
| [1. Access the lab](docs/01-access.md) | dCloud session, VPN, URLs and the certificate warning |
| [2. Check the lab is ready](docs/02-health.md) | The health page of the servers and clusters |
| [3. The simulator](docs/03-simulator.md) | Every part of the exam screen |
| [4. Work on a question](docs/04-question.md) | Connect to the server, flag, move between questions |
| [5. The right side tabs](docs/05-tabs.md) | Terminal, Docs, Solution and Notes |
| [6. Check your answers](docs/06-check.md) | One question or all of them |
| [7. Reset a question](docs/07-reset.md) | Start a question again |
| [Questions](docs/08-questions.md) | The 5 questions and their servers |
| [Topology](docs/09-topology.md) | Servers, IPs and users |
| [Troubleshooting](docs/10-troubleshooting.md) | What to do if something does not work |

Do you prefer a document? [Open this guide as a PDF](docs/cka-lab-demo.pdf).
