# Build Your Own LLM Chatbot — Gemini Version (IDLE / VS Code) 🤖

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

## Step 1: Get Your Free Gemini API Key

An API Key is like a password that lets your code talk to Google's AI model.

1. Go to [Google AI Studio](https://aistudio.google.com/apikey).
2. Sign in with your Google account.
3. Click **Create API Key**.
4. Copy the key it gives you (a long string of letters and numbers). Keep it safe —
   don't share it publicly!

---

## Step 2: Create Your Project Folder

1. Create a new folder anywhere on your computer, e.g. `gemini-chatbot`.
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
API_KEY=paste_your_gemini_api_key_here
```

No quotes, no spaces around the `=`. Save the file.

---

## Step 4: Install the Required Libraries

Open a **terminal** (in VS Code: **Terminal → New Terminal**. In IDLE, open your
system's Command Prompt / Terminal app separately) and run:

```
python -m pip install google-generativeai python-dotenv
```

- `google-generativeai` lets us talk to Gemini.
- `python-dotenv` lets us read that `.env` file we just made.

---

## Step 5: Set Up the Model

Open `chatbot.py` and add this code:

```python
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")
MODEL_NAME = "gemini-3-flash-preview"

genai.configure(api_key=API_KEY)
MODEL = genai.GenerativeModel(MODEL_NAME)
```

**What's happening here?**
- `import` brings in the tools (libraries) we need.
- `load_dotenv()` reads your `.env` file so Python can see the values inside it.
- `os.getenv("API_KEY")` grabs the key you stored in Step 3.
- `MODEL_NAME` is which Gemini model we want to use.
- `MODEL` is our variable that holds the actual AI model, ready to use.

---

## Step 6: Test the Model

Add this to the bottom of `chatbot.py`, then run the file (in VS Code: click the
▶️ Run button, or in IDLE: press `F5`):

```python
response = MODEL.generate_content("Hello!")
print(response.text)
```

If you see a reply printed in the terminal/Shell window, congrats — you just
talked to an AI using code! 🎉

Once it works, you can delete these two test lines before moving on.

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

## Step 8: Turn Our Chatbot Steps Into Functions

Add these two functions to `chatbot.py`:

```python
def start_new_chat():
    chat_session = MODEL.start_chat(history=[])
    return chat_session

def send_message_to_chat(chat_session, user_text):
    response = chat_session.send_message(user_text)
    return response.text
```

**What's happening here?**
- `start_new_chat()` has no parameters — it just starts a fresh conversation with
  Gemini and returns it. We'll call this once, at the very start.
- `send_message_to_chat(chat_session, user_text)` takes two parameters: the
  ongoing chat session, and whatever the user typed. It sends the message to
  Gemini and returns the AI's reply as text.

---

## Step 9: Build the Chat Loop

Now let's build the real chatbot. This uses a `while` loop so it keeps chatting
forever until you type `[EXIT]`. It also remembers your messages in a list called
`chat_history`, and can print that history if you type `[HISTORY]`.

Add this to the bottom of `chatbot.py`:

```python
chat_session = start_new_chat()
chat_history = []

while True:
    user_input = input("You: ")

    if user_input == "[EXIT]":
        break
    elif user_input == "[HISTORY]":
        for message in chat_history:
            print(message)
    else:
        reply = send_message_to_chat(chat_session, user_input)
        print("AI:", reply)
        chat_history.append(user_input)
```

**How it works, line by line:**
- `chat_session = start_new_chat()` — calls our function from Step 8 to start a
  fresh conversation, so the AI remembers what you said earlier.
- `chat_history = []` — an empty list where we'll store everything you typed.
- `while True:` — an infinite loop, since `True` is always `True`.
- `user_input = input("You: ")` — waits for you to type something.
- `if user_input == "[EXIT]": break` — typing `[EXIT]` stops the loop.
- `elif user_input == "[HISTORY]":` — typing `[HISTORY]` prints everything
  you've said so far, one message per line.
- `else:` — for any normal message, we call `send_message_to_chat(...)` to get
  the AI's reply, print it, and save your message into `chat_history`.

> 📝 Note: We just used plain `print("AI:", reply)` here instead of
> `display(Markdown(...))`, because that was a Colab-only trick for showing
> formatted text. In a regular terminal, `print()` is all we need — you might
> just see some stray `**` or `#` symbols if Gemini replies in Markdown
> formatting, and that's totally normal.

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

You now have your own working AI chatbot running locally on your computer, built
using variables, loops, lists, if/elif/else, **and functions**!

### Full Code (all steps combined)

```python
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")
MODEL_NAME = "gemini-3-flash-preview"

genai.configure(api_key=API_KEY)
MODEL = genai.GenerativeModel(MODEL_NAME)

# Functions
def start_new_chat():
    chat_session = MODEL.start_chat(history=[])
    return chat_session

def send_message_to_chat(chat_session, user_text):
    response = chat_session.send_message(user_text)
    return response.text

# Chat loop
chat_session = start_new_chat()
chat_history = []

while True:
    user_input = input("You: ")

    if user_input == "[EXIT]":
        break
    elif user_input == "[HISTORY]":
        for message in chat_history:
            print(message)
    else:
        reply = send_message_to_chat(chat_session, user_input)
        print("AI:", reply)
        chat_history.append(user_input)
```

Remember: this file needs a `.env` file in the **same folder** containing your
`API_KEY=...` line, and you must run `pip install google-generativeai python-dotenv`
in the terminal first.

---

### 🆚 What Changed From the Colab Version?

| | Colab | IDLE / VS Code |
|---|---|---|
| Install libraries | `!pip install ...` in a cell | `pip install ...` in a terminal |
| Store API key | Colab Secrets (key icon 🔑) | `.env` file + `python-dotenv` |
| Get the key in code | `userdata.get("API_KEY")` | `os.getenv("API_KEY")` |
| Show formatted replies | `display(Markdown(reply))` | `print("AI:", reply)` |
| Run the code | Click ▶️ on each cell | Run the whole `.py` file (`F5` / ▶️ button) |

Everything else — the loop, the `if`/`elif`/`else`, the functions, and the
`[EXIT]`/`[HISTORY]` commands — works exactly the same!