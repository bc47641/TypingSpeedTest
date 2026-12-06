import random 
import time  
import streamlit as st 

history_file = "history.txt" 
WORD_COUNT = 10


WORDS = {
    "Easy": [
        "cat", "dog", "sun", "hat", "cup", "pen", "box", 
        "sky", "map", "red", "run", "big", "car", 
        "bed", "ant", "bat", "bee", "cow", "egg", "fox", 
        "gum", "hen", "ice", "jam", "key", "log", "net", 
        "owl", "pig", "star", "moon", "fish", "book", "milk",
        "door", "tree", "bird", "blue", "frog", "jump"
    ],
    "Medium": [
        "apple", "beach", "chair", "dance", "eagle", "flame", "grape", 
        "house", "image", "juice", "koala", "lemon", "mouse", "night", "ocean", "piano", 
        "queen", "river", "snake", "tiger", "water", "zebra", "bridge", "planet", "circle", "market", 
        "forest", "castle", "silver", "button", "orange", 
        "travel", "summer", "friend", "basket", "candle", "ticket", "mirror", "island"
    ],
    "Hard": [
        "algorithm", "recursion", "variable", "function", "iteration", "database", "interface", "parameter", "dictionary", 
        "exception", "inheritance","compiler", "framework", "boolean", "syntax", "encryption", "debugging",
        "repository", "abstraction", "pointer", "asynchronous", "concurrency", 
        "polymorphism", "encapsulation", "architecture", "synchronization", "vulnerability", 
        "optimization", "deserialization", "infrastructure"
    ],
}


def load_history():
    history = [] 
    try:
        with open(history_file) as f: 
            for line in f:  
                parts = line.strip().split(",")  
                if len(parts) == 3: 
                    history.append({"level": parts[0], "wpm": float(parts[1]), "accuracy": float(parts[2])})
    except FileNotFoundError:  
        pass  

    return history 


def save_history(history):
    with open(history_file, "w") as f:  
        for i in history:  
            f.write(f"{i['level']},{i['wpm']},{i['accuracy']} \n")  


# make the text the user has to type
def make_text(level):
    words = [] 

    for _ in range(WORD_COUNT): 
        words.append(random.choice(WORDS[level]))  # add a random word of this level

    return " ".join(words)  


# counts how many typed letters match the target text
def correct_chars(typed, target):
    total = 0 

    for i in range(min(len(typed), len(target))):  
        if typed[i] == target[i]:  
            total += 1  

    return total  


# calculates words per minute (one word is counted as 5 letters)
def calc_wpm(chars, seconds):
    if seconds <= 0:  
        return 0
    return (chars / 5) / (seconds / 60)  # words divided by minutes


# makes coloured text using streamlit colours
def colored_text(typed, target):
    text = ""  
    for i in range(len(target)):  
        letter = target[i]  # the letter we are showing
        if letter == " ":  # spaces are shown as an underscore so their colour is visible
            letter = "_"

        if i >= len(typed):  
            text += f":gray-background[{letter}]"
        elif typed[i] == target[i]:  
            text += f":green-background[{letter}]"
        else:  
            text += f":red-background[:red[**{letter}**]]" 
        
    return text 


# makes a new test 
def new_test():
    st.session_state.target = make_text(st.session_state.level) 
    st.session_state.start_time = None  
    st.session_state.result = None 
    st.session_state.test_id += 1 


# runs every time the user types a letter in the typing box
def on_type():
    if st.session_state.result is not None:  # the test is already finished
        return
    
    typed = st.session_state[f"typed_{st.session_state.test_id}"]  # what the user typed so far

    if st.session_state.start_time is None and len(typed) > 0:  # the first letter was typed
        st.session_state.start_time = time.time()  # start the timer 

    if len(typed) >= len(st.session_state.target):  
        finish_test(typed) 



# works out the results when the user has typed the whole text
def finish_test(typed):

    target = st.session_state.target  # the text they were supposed to type
    elapsed = time.time() - st.session_state.start_time  # seconds the test took
    correct = correct_chars(typed, target)  # num of correct letters


    wpm = calc_wpm(correct, elapsed)  # wpm
    accuracy = correct / len(target) * 100  # percent of letters that are correct

    st.session_state.result = {"typed": typed, "wpm": wpm, "accuracy": accuracy, "elapsed": elapsed} # save the important info to results

    st.session_state.history.append({"level": st.session_state.level,"wpm": round(wpm, 1), "accuracy": round(accuracy, 1)})  # add to history
    
    save_history(st.session_state.history)  # write the history to the text file



# deletes saved result
def clear_history():
    st.session_state.history = [] 

    save_history(st.session_state.history)  



# -----------------------------------------------------------------------------------------------------------------------------------------------

# load default settings if the file doesn't exist yet or is empty
if "history" not in st.session_state:
    st.session_state.history = load_history()  
    st.session_state.level = "Easy" 
    st.session_state.test_id = 0  
    new_test()  

st.title("Typing Speed Test")  
st.selectbox("Difficulty", list(WORDS), key="level", on_change=new_test)  # difficulty dropdown menu
st.button("New Test", on_click=new_test) # new test button


if st.session_state.result is None:  # if the user has not finished a test yet!
    st.subheader("Click the box and start typing. The timer starts on your first key:")  

    typed_now = st.session_state.get(f"typed_{st.session_state.test_id}", "")
    st.markdown(colored_text(typed_now, st.session_state.target))
    
    st.text_input("Type here (test ends when you reach the end of the text)", key=f"typed_{st.session_state.test_id}", on_change=on_type, live="0ms")  # checks every key press
else:  # the user submitted. show the results
    result = st.session_state.result 

    col1, col2, col3 = st.columns(3)   # results shown as a table with 3 cols
    col1.metric("WPM", f"{result['wpm']:.1f}")  # wpm
    col2.metric("Accuracy", f"{result['accuracy']:.1f}%")  # accuracy taken
    col3.metric("Time", f"{result['elapsed']:.1f}s")   # time taken

    # show the right and wrong letters in colour
    st.markdown(colored_text(result["typed"], st.session_state.target))  


# draw graph

st.subheader("WPM History")  
if len(st.session_state.history) == 0:  
    st.write("No results yet.")  

else: 
    recent = []  
    for h in st.session_state.history: 
        recent.append(h["wpm"]) 
    st.line_chart(recent) 

# reset
st.button("Clear history", on_click=clear_history)