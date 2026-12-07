Video Link: https://share.vidyard.com/watch/8JpsAUPSy1Ezcid3Gr9FNv

<h1>Typing Speed Test: Interactive Typing Practice Simulator</h1> 

I built an interactive typing practice tool using Python and Streamlit that feels just like a real typing test. 
You pick a difficulty level and start typing the words. The letters turn green or red as you type that way you catch mistakes right away. 
Once you finish typing the sentence, it gives you your WPM, accuracy, and total time. 
In addition it displays your result on a graph. 

<h2>Features</h2>
<ul>
  <li>Three difficulty levels (Easy, Medium, Hard) with different word lists</li>
  <li>Live feedback as you type</li>
  <li>The timer starts on your first key press and stops when you reach the end of the text</li>
  <li>Displays your results (WPM, Accuracy and Time Taken)</li>
  <li>You can try as many times as you want by clicking the Test Button</li>
  <li>A WPM graph that displays all your previous tests. You also have the option to reset your history</li>
</ul>


<h2>Requirements And Installation</h2>
<ul>
  <li>Python</li>
  <li>Streamlit 1.64 or newer </li>
</ul>

<pre><code>pip install -r requirements.txt</code></pre>

<h2>How To Run</h2>
<pre><code>streamlit run app.py</code></pre>

<h2>How To Use</h2>
<ol>
  <li>Choose a difficulty from the dropdown menu</li>
  <li>Click the typing box and start typing the text shown above it. The timer starts on your first key.</li>
  <li>Watch the letters changes colours as you type (Red = Wrong, Green = Correct)</li>
  <li>When you reach the end of the text. It displays your results</li>
  <li>Press the new test button to try again</li>
  <li>You can watch your progress in the graph at the bottom</li>
  <li>Press Clear History to delete your past results</li>
</ol>

<h2>Lesson Learned</h2>
Building this typing test taught me a lot about how Streamlit works. 
Because it reruns the entire script every time you interact with the page, anything that needs to stick around like the current prompt, the timer, and past scores has to be in st.session_state.
Early on, my WPM calculations felt completely off because the clock was ticking while I was just clicking around the screen. 
Fixing the timer to start on the very first keypress made the numbers much more accurate. 
Finally, I used a plain text file to save and load session data, making sure the progress graph doesn't wipe itself whenever the app closes.


<h2>Opportunities</h2>
<ul>
  <li>Add a "most missed keys" report so the app tells you which letters to practice</li>
  <li>Add a countdown mode (15 or 60 seconds) like other typing tests</li>
  <li>Show a live WPM counter while typing, not only at the end</li>
  <li>Add punctuation and numbers as an option</li>
</ul>

<h2>Wins</h2>
What I'm most proud of is the live coloring. 
Seeing each letter turn green or red as you type makes the app feel like an actual typing test. 
I'm also really glad I managed to create a working app. Seeing real progress show up on the history graph is pretty rewarding. 



