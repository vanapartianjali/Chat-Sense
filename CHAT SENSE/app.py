import streamlit as st
import time
import io
import csv
import sys
import os

from custom_modules import func_use_extract_data as func
from custom_modules import func_analysis as analysis

# to disable warning by file_uploader going to convert into io.TextIOWrapper

# ------------------------------------------------

# Sidebar and main screen text and title.
st.title("WhatsApp Chat Sense 😃")
st.markdown(
    "This app is used to analyze your WhatsApp Chat using the exported text file 📁."
)
st.sidebar.image("./assets/images/banner.jpeg", use_column_width=True)
st.sidebar.title("Analyze:")
st.sidebar.markdown(
    "This app is used to analyze your WhatsApp Chat using the exported text file 📁."
)

st.sidebar.markdown('**How to export chat text file?**')
st.sidebar.text('Follow the steps 👇:')
st.sidebar.text('1) Open the individual or group chat.')
st.sidebar.text('2) Tap options > More > Export chat.')
st.sidebar.text('3) Choose export without media.')

st.sidebar.markdown('*You are all set to go 😃*.')
# -------------------------------------------------

# Upload feature for txt file and drop-down menu for date format selection
st.sidebar.markdown('**Upload your chat text file:**')
date_format = st.sidebar.selectbox(
    'Please select the date format of your file:',
    ('mm/dd/yyyy', 'mm/dd/yy', 'dd/mm/yyyy', 'dd/mm/yy', 'yyyy/mm/dd', 'yy/mm/dd'),
    key='0'
)
filename = st.sidebar.file_uploader("Upload your chat text file", type=["txt"])

st.sidebar.markdown("**Don't worry your data is not stored!**")
st.sidebar.markdown("**Feel free to use 😊.**")

# ===========================================================

if filename is not None:
    st.write("File uploaded successfully.")
    print("File uploaded successfully.")

    # Load data function
    @st.cache_data
    def load_data(date_format=date_format):
        file_contents = []
        st.write("Starting to load data...")
        print("Starting to load data...")

        if filename is not None:
            content = filename.read().decode('utf-8')
            st.write("File content read successfully.")
            print("File content read successfully.")

            # Use StringIO object to create a file-like object
            with io.StringIO(content) as f:
                reader = csv.reader(f, delimiter='\n')
                for each in reader:
                    if len(each) > 0:
                        file_contents.append(each[0])
                    else:
                        file_contents.append('')
        else:
            st.error("Please upload the WhatsApp chat dataset!")

        st.write("File content processed into list.")
        print("File content processed into list.")
        return func.read_data(file_contents, date_format)

    try:
        data = load_data()
        st.write("Data loaded successfully.")
        print("Data loaded successfully.")

        if data.empty:
            st.error("Please upload the WhatsApp chat dataset!")
            print("Data is empty.")

        if st.sidebar.checkbox("Show raw data", True):
            st.write(data)
            print("Raw data displayed.")

        # ------------------------------------------------

        # Members involved in the chat
        st.sidebar.markdown("### To Analyze, select:")
        names = analysis.authors_name(data)
        st.write("Author names extracted successfully.")
        print("Author names extracted successfully.")

        names.append('All')
        member = st.sidebar.selectbox("Member Name", names, key='1')

        if not st.sidebar.checkbox("Hide", True):
            try:
                if member == "All":
                    st.markdown(
                        "### Analyze {} members together:".format(member))
                    st.markdown(analysis.stats(data), unsafe_allow_html=True)
                    st.write("Stats for all members displayed successfully.")
                    print("Stats for all members displayed successfully.")

                    st.write("**Top 10 frequent use emoji:**")
                    emoji = analysis.popular_emoji(data)
                    st.write("Popular emojis fetched successfully.")
                    print("Popular emojis fetched successfully.")
                    for e in emoji[:10]:
                        st.markdown('**{}** : {}'.format(e[0], e[1]))

                    st.write('**Visualize emoji distribution in pie chart:**')
                    st.plotly_chart(analysis.visualize_emoji(data))
                    print("Emoji pie chart displayed.")

                    st.markdown('**Word Cloud:**')
                    st.text(
                        "This will show the cloud of words which you use, larger the word size most often you use.")
                    st.pyplot(analysis.word_cloud(data))
                    print("Word cloud displayed.")

                    time.sleep(0.2)

                    st.write('**Most active date:**')
                    st.pyplot(analysis.active_date(data))
                    print("Active date chart displayed.")

                    time.sleep(0.2)

                    st.write('**Most active time for chat:**')
                    st.pyplot(analysis.active_time(data))
                    print("Active time chart displayed.")

                    st.write(
                        '**Day-wise distribution of messages:**')
                    st.plotly_chart(analysis.day_wise_count(data))
                    print("Day-wise distribution chart displayed.")

                    st.write('**Number of messages over time:**')
                    st.plotly_chart(analysis.num_messages(data))
                    print("Messages over time chart displayed.")

                    st.write('**Chatter:**')
                    st.plotly_chart(analysis.chatter(data))
                    print("Chatter distribution displayed.")

                else:
                    # Fix: Use .copy() to avoid warnings
                    member_data = data[data['Author'] == member].copy()
                    st.markdown("### Analyze {} chat:".format(member))
                    st.markdown(analysis.stats(member_data), unsafe_allow_html=False)
                    st.write("Stats for {} displayed.".format(member))
                    print("Stats for {} displayed.".format(member))

                    st.write("**Top 10 Popular emoji:**")
                    emoji = analysis.popular_emoji(member_data)
                    st.write("Popular emojis for {} fetched.".format(member))
                    print("Popular emojis for {} fetched.".format(member))
                    for e in emoji[:10]:
                        st.markdown('**{}** : {}'.format(e[0], e[1]))

                    st.write('**Visualize emoji distribution in pie chart:**')
                    st.plotly_chart(analysis.visualize_emoji(member_data))
                    print("Emoji pie chart for {} displayed.".format(member))

                    st.markdown('**Word Cloud:**')
                    st.text(
                        "This will show the cloud of words which you use, larger the word size most often you use.")
                    st.pyplot(analysis.word_cloud(member_data))
                    print("Word cloud for {} displayed.".format(member))

                    time.sleep(0.2)

                    st.write(
                        '**Most active date of {} on WhatsApp:**'.format(member))
                    st.pyplot(analysis.active_date(member_data))
                    print("Active date chart for {} displayed.".format(member))

                    time.sleep(0.2)

                    st.write('**When {} is active for chat:**'.format(member))
                    st.pyplot(analysis.active_time(member_data))
                    print("Active time chart for {} displayed.".format(member))

                    st.write(
                        '**Day-wise distribution of messages for {}:**'.format(member))
                    st.plotly_chart(analysis.day_wise_count(member_data))
                    print("Day-wise distribution chart for {} displayed.".format(member))

                    st.write('**Number of messages over time:**')
                    st.plotly_chart(analysis.num_messages(member_data))
                    print("Messages over time chart for {} displayed.".format(member))

            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")
                print(f"Error occurred: {str(e)}")

    except Exception as e:
        st.error(f"Something is wrong in loading the data! Error: {str(e)}")
        print(f"Error in loading data: {str(e)}")

st.sidebar.markdown(
    "![built with love](https://forthebadge.com/images/badges/built-with-love.svg)")
st.sidebar.markdown(
    "![smile please](https://forthebadge.com/images/badges/makes-people-smile.svg)")
