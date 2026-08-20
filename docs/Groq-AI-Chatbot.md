# Build Your Own LLM Chatbot — Groq Version (IDLE / VS Code) ⚡

This is the same chatbot as the Colab tutorial, but adapted to run on your own
computer using **IDLE** or **VS Code** instead of Google Colab.

You should already know: **variables, if/elif/else, while loops, and lists.**
Along the way, we'll also teach you **functions** (`def`).

> 💡 The big difference from Colab: there's no built-in "Secrets" tool and no
> `!pip install` magic. Instead, we'll install libraries using a **terminal**,
> and store our API key in a small file called `.env`.

---

## Step 0: Before You Start

Make sure you have:
- **Python installed** (3.9 or newer). Check by opening a terminal/command prompt
  and typing `python --version`.
- Either **IDLE** (comes bundled with Python) or **VS Code** with the Python
  extension installed.

---

## Step 1: Get Your Free Groq API Key

An API Key is like a password that lets your code talk to the AI model.

1. Go to [Groq Console](https://console.groq.com/keys).
2. Sign in (you can use your Google account).
3. Click **Create API Key**.
4. Give it any name you like, then click **Submit**.
5. Copy the key it gives you (a long string of letters and numbers). Keep it safe —
   don't share it publicly! You won't be able to see it again after you close the
   popup, so copy it now.

---

## Step 2: Create Your Project Folder

1. Create a new folder anywhere on your computer, e.g. `groq-chatbot`.
2. Open that folder in VS Code (**File → Open Folder**), or if you're using IDLE,
   just remember this folder's location — you'll save your files here.
3. Inside this folder, create two files:
   - `chatbot.py` — this is where our code goes.
   - `.env` — this is where we'll hide our API key (yes, the filename really
     starts with a dot).

> 🔑 Think of `.env` like the Colab "Secrets" tool — it keeps your key separate
> from your code, so you don't accidentally share it if you send your code to
> someone else.

---

## Step 3: Store Your API Key in `.env`

Open the `.env` file and add this single line (paste your real key in place of
the placeholder):

```
GROQ_API_KEY=paste_your_groq_api_key_here
```

No quotes, no spaces around the `=`. Save the file.

---

## Step 4: Install the Required Libraries

Open a **terminal** (in VS Code: **Terminal → New Terminal**. In IDLE, open your
system's Command Prompt / Terminal app separately) and run:

```
pip install groq python-dotenv
```

- `groq` lets us talk to Groq's models.
- `python-dotenv` lets us read that `.env` file we just made.

---

## Step 5: Set Up the Model

Open `chatbot.py` and add this code:

```python
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.3-70b-versatile"

client = Groq(api_key=API_KEY)
```

**What's happening here?**
- `import` brings in the tools (libraries) we need.
- `load_dotenv()` reads your `.env` file so Python can see the values inside it.
- `os.getenv("GROQ_API_KEY")` grabs the key you stored in Step 3.
- `MODEL_NAME` is which model we want to use (this one is Meta's Llama 3.3, run by
  Groq).
- `client` is our variable that holds the connection to Groq, ready to use.

---

## Step 6: Test the Model

Add this to the bottom of `chatbot.py`, then run the file (in VS Code: click the
▶️ Run button, or in IDLE: press `F5`):

```python
response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {"role": "user", "content": "Hello!"}
    ]
)

print(response.choices[0].message.content)
```

**Quick note on `{"role": "user", "content": "Hello!"}`:**
This is called a **dictionary** — think of it like a labeled box. Instead of
accessing items by position (like `sample_list[0]`), you access them by label
(like `"role"` or `"content"`). Here, `"role"` says *who* is talking (`"user"` is
you), and `"content"` is *what* they said.

If you see a reply printed in the terminal/Shell window, congrats — you just
talked to an AI using code! 🎉

Once it works, you can delete these test lines before moving on.

---

## Step 7: Learn Functions (`def`)

Before we build the full chatbot, let's learn one new concept: **functions**.

You already know things like `print()` and `input()` — those are functions that
were built for you. A function is just a **named, reusable block of code** that
does a specific job. You can also write your own!

Here's the basic syntax:

```python
def function_name(parameter):
    # code that runs when the function is called
    return something
```

- `def` tells Python "I'm creating a function."
- `function_name` is whatever you want to call it.
- `parameter` (inside the parentheses) is an input value the function can use.
  You can have zero, one, or multiple parameters.
- `return` sends a value back out of the function, so you can use it elsewhere.
- Just like `if` and `while`, the code inside the function is indented (one tab
  to the right).

Try this example (feel free to run it, then delete it once you understand it):

```python
def greet(name):
    greeting = "Hello, " + name + "!"
    return greeting

message = greet("Yurii")
print(message)
```

**What's happening here?**
- We defined a function called `greet` that takes one parameter, `name`.
- Inside, it builds a greeting string and `return`s it.
- `greet("Yurii")` **calls** the function, passing in `"Yurii"` as the value for
  `name`. The result gets stored in `message`.
- Running the `def` block doesn't print anything by itself — it just creates the
  function. You have to *call* it (like `greet("Yurii")`) to actually use it.

---

## Step 8: Turn Our Chatbot Steps Into a Function

Unlike Gemini, Groq doesn't automatically remember previous messages for us — we
have to keep our own list called `messages`, and add to it every time someone
(you or the AI) says something. Let's wrap that logic into one reusable function.

Add this to `chatbot.py`:

```python
def send_message_to_chat(messages, user_text):
    messages.append({"role": "user", "content": user_text})

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )
    reply = response.choices[0].message.content

    messages.append({"role": "assistant", "content": reply})

    return reply
```

**What's happening here?**
- `send_message_to_chat(messages, user_text)` takes two parameters: the running
  list of messages so far, and whatever the user just typed.
- It adds your message to `messages` as a dictionary with `"role": "user"`.
- It sends the whole `messages` list to Groq (so the AI has the full conversation
  as context), and grabs the AI's reply.
- It adds the AI's reply back into `messages` too, with `"role": "assistant"`, so
  the next question still has full context.
- It `return`s just the reply text, which we'll print in our chat loop.

Since `messages` is a list, and lists in Python are passed around by reference,
the `.append()` calls inside the function directly update the same `messages`
list we pass in — we don't need to return it separately.

---

## Step 9: Build the Chat Loop

Now let's build the real chatbot. This uses a `while` loop so it keeps chatting
forever until you type `[EXIT]`. It also remembers your messages in a list called
`chat_history`, and can print that history if you type `[HISTORY]`.

Add this to the bottom of `chatbot.py`:

```python
messages = []
chat_history = []

while True:
    user_input = input("You: ")

    if user_input == "[EXIT]":
        break
    elif user_input == "[HISTORY]":
        for message in chat_history:
            print(message)
    else:
        reply = send_message_to_chat(messages, user_input)
        print("AI:", reply)
        chat_history.append(user_input)
```

**How it works, line by line:**
- `messages = []` — an empty list that stores the full conversation (both your
  messages and the AI's replies), so the AI has context each turn.
- `chat_history = []` — a separate, simpler list that just stores what *you*
  typed, for the `[HISTORY]` command.
- `while True:` — an infinite loop, since `True` is always `True`.
- `user_input = input("You: ")` — waits for you to type something.
- `if user_input == "[EXIT]": break` — typing `[EXIT]` stops the loop.
- `elif user_input == "[HISTORY]":` — typing `[HISTORY]` prints everything
  you've said so far, one message per line.
- `else:` — for any normal message, we call `send_message_to_chat(...)` to get
  the AI's reply, print it, and save your message into `chat_history`.

---

## Step 10: Run It!

- **In VS Code:** Click the ▶️ Run button (top-right), or right-click the file
  and choose **Run Python File in Terminal**.
- **In IDLE:** Press `F5`, or go to **Run → Run Module**.

A window will pop up asking `You:` — type away! Try:
- A normal question, like `What's the capital of France?`
- `[HISTORY]` to see everything you've said so far
- `[EXIT]` to end the chat

---

## 🎉 You're Done!

You now have your own working AI chatbot — powered by Groq's free, fast models —
running locally on your computer, built using variables, loops, lists,
if/elif/else, **and functions**!

### Full Code (all steps combined)

```python
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.3-70b-versatile"

client = Groq(api_key=API_KEY)

# Function
def send_message_to_chat(messages, user_text):
    messages.append({"role": "user", "content": user_text})

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )
    reply = response.choices[0].message.content

    messages.append({"role": "assistant", "content": reply})

    return reply

# Chat loop
messages = []
chat_history = []

while True:
    user_input = input("You: ")

    if user_input == "[EXIT]":
        break
    elif user_input == "[HISTORY]":
        for message in chat_history:
            print(message)
    else:
        reply = send_message_to_chat(messages, user_input)
        print("AI:", reply)
        chat_history.append(user_input)
```

Remember: this file needs a `.env` file in the **same folder** containing your
`GROQ_API_KEY=...` line, and you must run `pip install groq python-dotenv` in
the terminal first.

---

### 🆚 What Changed From the Colab Version?

| | Colab | IDLE / VS Code |
|---|---|---|
| Install libraries | `!pip install ...` in a cell | `pip install ...` in a terminal |
| Store API key | Colab Secrets (key icon 🔑) | `.env` file + `python-dotenv` |
| Get the key in code | `userdata.get("GROQ_API_KEY")` | `os.getenv("GROQ_API_KEY")` |
| Run the code | Click ▶️ on each cell | Run the whole `.py` file (`F5` / ▶️ button) |

Everything else — the loop, the `if`/`elif`/`else`, the functions, and the
`[EXIT]`/`[HISTORY]` commands — works exactly the same!

---

### 🆚 Groq vs. Gemini — What's Different?

| | Gemini | Groq |
|---|---|---|
| Library | `google-generativeai` | `groq` |
| Remembers chat automatically? | Yes (`start_chat`) | No — we track `messages` ourselves |
| Free tier | Yes | Yes (very generous, and very fast!) |
| Underlying model | Google's Gemini | Open models like Meta's Llama |