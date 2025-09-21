


# cavendish -> popular
# green banana -> early bird
# blue java banana -> unique
# plantain -> strong
import streamlit as st



st.title(" The Ultimate 'What Kind of Banana Are You?' Quiz!")
st.subheader ("This quiz will determine what type of banana you are!")

with st.form(key='my_form'):

    st.header("1. You wake up. What's the first thing you do?:")
    q1_answer = st.radio( #NEW
        "Choose an option:",
        ('A. Text your friends back.', 
         'B. Get started on all of your work for the day.', 
         'C. Paint a picture.', 
         'D. Go workout.')
    )

    st.header("2. How are you feeling right now?:")
    q2_answer = st.radio( #NEW
        "Choose an option:",
        ('A. Happy', 
         'B. Productive.', 
         'C. Silly.', 
         'D. Confident.')
    )
  
    st.header("3. How would your friends describe you? ")
    q3_answer = st.multiselect( #NEW
        "Select all that apply:",
        ['Loud', 'Interesting', 'Smart', 'Boring', 'Strong', 'Reserved'],)
    st.form_submit_button("Submit")
       
    

st.header("4. What is your favorite sport?:")
q4_answer = st.radio( #NEW
        "Choose an option:",
        ('A. Football', 
         'B. Tennis.', 
         'C. Lacrosse.', 
         'D. Weightlifting.')
    )
    
st.header("5. How old are you?")
q5_answer = st.number_input( #NEW
        "Enter a number:",
        min_value=0, 
        max_value=100,
        value=0,
        step=1
    )

with st.form(key= "quiz_form"):
    submit_button = st.form_submit_button(label='Reveal My Banana Type! ') #NEW

if submit_button:
    
    cavendish = 0
    green_banana = 0
    blue_java_banana = 0
    plantain = 0

# cavendish -> popular
# green_banana -> early bird
# blue_java_banana -> unique
# plantain -> strong

#q1
    if q1_answer == 'A. Text your friends back.':
        cavendish += 1
    elif q1_answer == 'B. Get started on all of your work for the day.':
        green_banana += 1
    elif q1_answer == 'C. Paint a picture.':
        blue_java_banana += 1
    elif q1_answer == 'D. Go workout.':
        plantain += 1

# q2
    if q2_answer == 'A. Happy':
        cavendish += 1
    elif q2_answer == 'B. Productive.':
        green_banana += 1
    elif q2_answer == 'C. Silly.':
        blue_java_banana += 1
    elif q2_answer == 'D. Confident.':
        plantain += 1

#q3        
    if 'Loud' in q3_answer: blue_java_banana += 1
    if 'Interesting' in q3_answer: blue_java_banana += 2
    if 'Smart' in q3_answer: green_banana += 1
    if 'Boring' in q3_answer: cavendish += 1
    if 'Strong' in q3_answer: plantain += 2
    if 'Reserved' in q2_answer: green_banana += 1
    

#q4
    if q4_answer == 'A. Football':
        cavendish += 1
    elif q4_answer == 'B. Tennis.':
        green_banana += 1
    elif q4_answer == 'C. Lacrosse.':
        blue_java_banana += 1
    elif q4_answer == 'D. Weightlifting.':
        plantain += 1


#q5
    if q5_answer <= 12:
        blue_java_banana += 1
    elif q5_answer <23:
        cavendish += 1
    elif q5_answer <40:
        green_banana += 1
    else:
        plantain += 1

#results
    max_score = max(cavendish, blue_java_banana, green_banana, plantain) #NEW

    if max_score == cavendish:
        st.header("You are a cavendish banana!")
        st.write("You are known for your mild and sweet flavor. This is definitely the most popular type of banana (you're cool)")
    elif max_score == blue_java_banana:
        st.header("You are a blue java banana!")
        st.write("This is a very rare banana! You are unique and known to be extra sweet.")
    elif max_score == green_banana:
        st.header("You Are a green banana!")
        st.write("You are always early to everything! People admire your productivity. You're not everyone's cut of tea, but that is ok!")
    elif max_score == plantain:
        st.header("You are a plantain!")
        st.write("This banana is slightly bitter, but still very enjoyable. They are known for their strength. You love the beach and wish you were from a more tropical region.")
    else:
        st.header("You tied!")
        st.write("Take the test again to see if you get different results.")







