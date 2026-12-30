# 1. Access the lab

The lab lives inside a dCloud session. You need two things before you open it: **the session running** and **the VPN connected**.

## What you need

- Access to the dCloud session **Kubernetes CKA - Demo**.
- **Cisco Secure Client** (AnyConnect) installed on your computer.
- A browser: Chrome, Edge, Firefox or Safari.

## Step 1 - Start the dCloud session

1. Sign in to dCloud and open **Sessions**.
2. Find **Kubernetes CKA - Demo** and wait until it is active.
3. Click **View** to open the session.

The diagram shows only **Lab Access Web**. The other servers are hidden, but they are running. See [Topology](09-topology.md).

The documentation link of the session opens this guide.

> **Note:** after the session starts, give the servers a few minutes to boot.

## Step 2 - Get the VPN details

In the session view, open the panel on the left and expand **Cisco Secure Client Credentials**. It shows three values:

| Field | What it is |
|---|---|
| **VPN** | The address to type in Cisco Secure Client |
| **User** | The user of this session |
| **Password** | The password of this session |

> **Important:** these details are different in every session. Do not share them or publish them.

## Step 3 - Connect the VPN

1. Open **Cisco Secure Client**.
2. Paste the **VPN** address and click **Connect**.
3. Enter the **User** and **Password** of the session.
4. Wait until it says **Connected**.

## Step 4 - Open the lab

Copy the address you need and paste it in the browser.

**Simulator** - the exam screen:

```text
https://198.18.130.10
```

**Answer sheet** - your progress, the checks and the resets:

```text
https://198.18.130.10/hoja.html
```

**Environment Nodes Health** - the state of the servers:

```text
https://198.18.130.10/estado.html
```

**Without HTTPS**, if your browser blocks the certificate:

```text
http://198.18.130.10
```

## Step 5 - Accept the certificate

The first time, the browser says that the connection is not private. This is expected: the lab uses a self-signed certificate because the address is internal.

Click **Advanced**, and then **Proceed to 198.18.130.10**.

![Certificate warning](images/certificate.png)
