# Build Your Own LLM Chatbot — Groq Version ⚡

This is a beginner-friendly, copy-paste tutorial for building a chatbot powered by
**Groq's free LLMs** (like Llama 3.3) in Google Colab.

You should already know: **variables, if/elif/else, while loops, and lists.**
Along the way, we'll also teach you **functions** (`def`) — a new but important
concept we'll use to build the chatbot.

> 💡 Groq is a company that runs open-source AI models (like Meta's Llama) super
> fast, and offers a generous free tier. It's a great alternative to Gemini or
> ChatGPT.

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

## Step 2: Store Your API Key in Colab Secrets

We don't want to paste our key directly into the code (anyone who sees your
notebook could steal it). Instead, Colab has a **Secrets** feature to hide it safely.

1. Open a new Google Colab notebook.
2. On the left sidebar, click the **key icon** 🔑 (Secrets).
3. Click **+ Add new secret**.
4. Name it exactly: `GROQ_API_KEY`
5. Paste your Groq API key into the Value field.
6. Toggle **Notebook access** to ON.

---

## Step 3: Install the Groq Library

Copy this into a new Code Cell and run it (click the Play button, or press
`Shift + Enter`):

```python
!pip install -qU groq
```

This downloads the Python library that lets us use Groq's models.

---

## Step 4: Set Up the Model

Copy this into the next Code Cell and run it:

```python
from groq import Groq
from google.colab import userdata

API_KEY = userdata.get("GROQ_API_KEY")
MODEL_NAME = "llama-3.3-70b-versatile"

client = Groq(api_key=API_KEY)
```

**What's happening here?**
- `import` brings in the tools (libraries) we need.
- `userdata.get("GROQ_API_KEY")` grabs the secret key you stored in Step 2.
- `MODEL_NAME` is which model we want to use (this one is Meta's Llama 3.3, run by
  Groq).
- `client` is our variable that holds the connection to Groq, ready to use.

---

## Step 5: Test the Model

Let's make sure it works! Copy this into a new cell and run it:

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

## Step 7: Turn Our Chatbot Steps Into a Function

Unlike Gemini, Groq doesn't automatically remember previous messages for us — we
have to keep our own list called `messages`, and add to it every time someone
(you or the AI) says something. Let's wrap that logic into one reusable function.

Copy this into a new cell and run it:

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

## Step 8: Build the Chat Loop

Now let's build the real chatbot. This uses a `while` loop so it keeps chatting
forever until you type `[EXIT]`. It also remembers your messages in a list called
`chat_history`, and can print that history if you type `[HISTORY]`.

Copy this into a new cell and run it:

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
        print(reply)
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

## Step 9: Try It Out!

Run the cell from Step 8 and start chatting. Try:
- Typing a normal question, like `What's the capital of France?`
- Typing `[HISTORY]` to see everything you've said so far
- Typing `[EXIT]` to end the chat

---

## 🎉 You're Done!

You now have your own working AI chatbot — powered by Groq's free, fast models —
built using variables, loops, lists, if/elif/else, **and functions**!

### Full Code (all steps combined)

If you just want to copy the whole thing into one cell:

```python
# Install library (only needs to run once per notebook session)
!pip install -qU groq

# Setup
from groq import Groq
from google.colab import userdata

API_KEY = userdata.get("GROQ_API_KEY")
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
        print(reply)
        chat_history.append(user_input)
```

---

### 🆚 Groq vs. Gemini — What's Different?

| | Gemini | Groq |
|---|---|---|
| Library | `google-generativeai` | `groq` |
| Remembers chat automatically? | Yes (`start_chat`) | No — we track `messages` ourselves |
| Free tier | Yes | Yes (very generous, and very fast!) |
| Underlying model | Google's Gemini | Open models like Meta's Llama |

Everything else — the loop, the `if`/`elif`/`else`, functions, and the `[EXIT]`
and `[HISTORY]` commands — works exactly the same!
