# 3. Work on a question

<img src="images/question-panel.png" alt="Left side of the simulator" width="360">

| # | Part | What it does |
|---|---|---|
| 1 | **Title** | The number and the topic of the question |
| 2 | **Server** | The command to connect to the correct server |
| 3 | **Task** | What you have to do |
| 4 | **Flag** | Marks the question |
| 5 | **Previous / Next** | Moves between questions |
| 6 | **Check this question** | Checks your work on this question |

## Step 1 - Connect to the correct server

Every question is solved on a different server. The blue box has the command.

1. Click the command in the blue box: **one click copies it**.
2. Paste it in the terminal and press Enter.

You do not need a password. For example, for question 1:

```bash
ssh migk8s-cp-0
```

> **Tip:** any text with a gray background in the question is also copied with one click: names, images, paths. This avoids typing mistakes.

## Step 2 - Solve the task

Use `kubectl` in the terminal as you would in the exam. The short name `k` also works. If you need to be root:

```bash
sudo -i
```

## Step 3 - Go back before the next question

When you finish, go back to `node-1`:

```bash
exit
```

If you used `sudo -i`, run `exit` twice. The prompt must say `cisco@node-1` before you connect to another server.

## Flag a question

If you want to leave a question for later, click **⚑ Flag**, next to the title or at the top. The button turns orange and the question shows a ⚑ in the menu. Click it again to remove the flag.

<img src="images/flag.png" alt="Flagged question" width="700">

The flag is only a reminder: it does not change the result of the question.
