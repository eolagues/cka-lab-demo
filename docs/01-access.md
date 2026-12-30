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

The diagram shows only **Lab Access Web**. The other servers are hidden, but they are running. See [Topology](07-topology.md).

The documentation link of the session opens this guide.

> **Note:** after the session starts, give the servers a few minutes to boot.

## Step 2 - Get the VPN details

In the session view:

1. Click **Info**, in the bar at the top. A panel opens on the left.
2. In that panel, click **Cisco Secure Client Credentials** to expand it.
3. Copy the three values. You will use them in the next step.

<img src="images/vpn-details.png" alt="Info, Cisco Secure Client Credentials and the VPN details" width="560">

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

With the VPN connected, there are two ways to open the lab. Both take you to the same simulator.

### Option A - Copy the address

Copy **one** of these addresses and paste it in the browser.

**HTTP** (no warning):

```text
http://198.18.130.10
```

**HTTPS** (the browser shows a certificate warning the first time, see Step 5):

```text
https://198.18.130.10
```

### Option B - Open it from dCloud

1. In the diagram of the session, click **Lab Access Web**. A panel opens on the left.
2. In that panel, click **Remote Access** to expand it.
3. Click **Internal URL 1** (HTTP) or **Internal URL 2** (HTTPS).

<img src="images/dcloud-urls.png" alt="Lab Access Web, Remote Access and the two URLs" width="700">

> **Note:** these links also need the VPN. If the page does not open, go back to Step 3.

You do not need any other address: everything else opens with the buttons and links inside the lab.

## Step 5 - Accept the certificate (only when you connect with HTTPS)

This step is only needed when the address starts with `https://`. If you use `http://`, skip it. The first time, the browser says that the connection is not private. This is expected: the lab uses a self-signed certificate because the address is internal.

Click **Advanced**, and then **Proceed to 198.18.130.10**.

<img src="images/certificate.png" alt="Certificate warning" width="480">
