# Build Your Own LLM Chatbot — Gemini Version 🤖

This is a beginner-friendly, copy-paste tutorial for building a chatbot powered by
Google Gemini in Google Colab.

You should already know: **variables, if/elif/else, while loops, and lists.**
Along the way, we'll also teach you **functions** (`def`) — a new but important
concept we'll use to build the chatbot.

---

## Step 1: Get Your Free Gemini API Key

An API Key is like a password that lets your code talk to Google's AI model.

1. Go to [Google AI Studio](https://aistudio.google.com/apikey).
2. Sign in with your Google account.
3. Click **Create API Key**.
4. Copy the key it gives you (a long string of letters and numbers). Keep it safe —
   don't share it publicly!

---

## Step 2: Store Your API Key in Colab Secrets

We don't want to paste our key directly into the code (anyone who sees your
notebook could steal it). Instead, Colab has a **Secrets** feature to hide it safely.

1. Open a new Google Colab notebook.
2. On the left sidebar, click the **key icon** 🔑 (Secrets).
3. Click **+ Add new secret**.
4. Name it exactly: `API_KEY`
5. Paste your Gemini API key into the Value field.
6. Toggle **Notebook access** to ON.

---

## Step 3: Install the Gemini Library

Copy this into a new Code Cell and run it (click the Play button, or press
`Shift + Enter`):

```python
!pip install -qU google-generativeai
```

This downloads the Python library that lets us use Gemini.

---

## Step 4: Set Up the Model

Copy this into the next Code Cell and run it:

```python
import google.generativeai as genai
from google.colab import userdata
from IPython.display import Markdown

API_KEY = userdata.get("API_KEY")
MODEL_NAME = "gemini-3-flash-preview"

genai.configure(api_key=API_KEY)
MODEL = genai.GenerativeModel(MODEL_NAME)
```

**What's happening here?**
- `import` brings in the tools (libraries) we need.
- `userdata.get("API_KEY")` grabs the secret key you stored in Step 2.
- `MODEL_NAME` is which Gemini model we want to use.
- `MODEL` is our variable that holds the actual AI model, ready to use.

---

## Step 5: Test the Model

Let's make sure it works! Copy this into a new cell and run it:

```python
response = MODEL.generate_content("Hello!")
print(response.text)
```

If you see a reply printed out, congrats — you just talked to an AI using code! 🎉

---

## Step 6: Learn Functions (`def`)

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

Let's try a simple example. Copy this into a new cell and run it:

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
- Notice that running the `def` block doesn't print anything by itself — it just
  creates the function. You have to *call* it (like `greet("Yurii")`) to actually
  use it.

Why bother with functions? Because instead of repeating the same block of code
every time we want to do something (like "send a message to the AI and get a
reply"), we can write it once and just call it whenever we need it.

---

## Step 7: Turn Our Chatbot Steps Into Functions

Now let's wrap the Gemini logic into two small, reusable functions. Copy this
into a new cell and run it:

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

We'll call these two functions inside our chat loop next.

---

## Step 8: Build the Chat Loop

Now let's build the real chatbot. This uses a `while` loop so it keeps chatting
forever until you type `[EXIT]`. It also remembers your messages in a list called
`chat_history`, and can print that history if you type `[HISTORY]`.

Copy this into a new cell and run it:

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
        display(Markdown(reply))
        chat_history.append(user_input)
```

**How it works, line by line:**
- `chat_session = start_new_chat()` — calls our function from Step 7 to start a
  fresh conversation. Unlike Step 5, this remembers what you said earlier, so the
  AI has context.
- `chat_history = []` — an empty list where we'll store everything you typed.
- `while True:` — an infinite loop, since `True` is always `True`.
- `user_input = input("You: ")` — waits for you to type something.
- `if user_input == "[EXIT]": break` — typing `[EXIT]` stops the loop.
- `elif user_input == "[HISTORY]":` — typing `[HISTORY]` prints everything
  you've said so far, one message per line.
- `else:` — for any normal message, we call `send_message_to_chat(...)` to get
  the AI's reply, show it with `display(Markdown(...))` (so formatting like bold
  text shows up nicely), and save your message into `chat_history`.

---

## Step 9: Try It Out!

Run the cell from Step 8 and start chatting. Try:
- Typing a normal question, like `What's the capital of France?`
- Typing `[HISTORY]` to see everything you've said so far
- Typing `[EXIT]` to end the chat

---

## 🎉 You're Done!

You now have your own working AI chatbot, built using variables, loops, lists,
if/elif/else, **and functions** — congrats on learning a brand new concept!

### Full Code (all steps combined)

If you just want to copy the whole thing into one cell:

```python
# Install library (only needs to run once per notebook session)
!pip install -qU google-generativeai

# Setup
import google.generativeai as genai
from google.colab import userdata
from IPython.display import Markdown

API_KEY = userdata.get("API_KEY")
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
        display(Markdown(reply))
        chat_history.append(user_input)
```
