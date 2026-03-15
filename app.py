import base64
import streamlit as st
import pandas as pd
import os
from PIL import Image
import matplotlib.pyplot as plt

st.set_page_config(page_title="Експертне голосування")

objects = [
    {"name": "Sirius", "img": "images/sirius.jpg"},
    {"name": "Black Hole", "img": "images/blackhole.jpg"},
    {"name": "Mercury", "img": "images/mercury.jpg"},
    {"name": "Venus", "img": "images/venus.jpg"},
    {"name": "Andromeda", "img": "images/andromeda.jpg"},
    {"name": "Earth", "img": "images/earth.jpg"},
    {"name": "Mars", "img": "images/mars.jpg"},
    {"name": "Wormhole", "img": "images/wormholes.jpg"},
    {"name": "Jupiter", "img": "images/jupiter.jpg"},
    {"name": "Saturn", "img": "images/saturn.jpg"},
    {"name": "Uranus", "img": "images/uranus.jpg"},
    {"name": "Neptune", "img": "images/neptune.jpg"},
    {"name": "Pluto", "img": "images/pluto.jpg"},
    {"name": "Moon", "img": "images/moon.jpg"},
    {"name": "Europa", "img": "images/europa.jpg"},
    {"name": "Titan", "img": "images/titan.jpg"},
    {"name": "Milky Way", "img": "images/milkyway.jpg"},
    {"name": "Callisto", "img": "images/callisto.jpg"},
    {"name": "Sun", "img": "images/sun.jpg"},
    {"name": "Comet", "img": "images/comet.jpg"},

]

def set_gif_background(gif_path):
    with open(gif_path, "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode()

    st.markdown(
        f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            background-image: url("data:image/gif;base64,{b64}");
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        [data-testid="stHeader"], [data-testid="stAppViewContainer"] {{
            background-color: rgba(0, 0, 0, 0); 
        }}

        .block-container {{
            background-color: rgba(0, 0, 0, 0.6);
            border-radius: 20px;
            padding: 2rem;
            margin-top: 2rem;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_gif_background("images/starfield.gif")

st.markdown(
    """
    <style>
    h1, h2, h3, h4, h5, h6 {
        color: #00FFFF;
    }

    .stButton>button {
    background: linear-gradient(90deg, #4B0082, #00008B);
    color: white;
    font-weight: bold;
    border-radius: 10px;
    transition: all 0.3s ease;
}
    .stDataFrame {
        background-color: rgba(0,0,0,0.5) !important;
        color: #ffffff !important;
    }

    .stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0 0 5px #8A2BE2, 0 0 25px #1E90FF; 
}

.stImage img {
    border-radius: 15px;
    box-shadow: 0 0 5px rgba(138, 43, 226, 0.6), 0 0 5px rgba(30, 144, 255, 0.5);
    animation: glow 6s infinite alternate;
    animation-delay: calc(var(--i) * 0.5s);
}

@keyframes glow {
    0% {
        box-shadow: 0 0 8px rgba(138, 43, 226, 0.6), 0 0 8px rgba(30, 144, 255, 0.5);
    }
    50% {
        box-shadow: 0 0 20px rgba(138, 43, 226, 0.8), 0 0 20px rgba(30, 144, 255, 0.7);
    }
    100% {
        box-shadow: 0 0 20px rgba(138, 43, 226, 0.6), 0 0 10px rgba(30, 144, 255, 0.5);
    }
}
    </style>
    """,
    unsafe_allow_html=True
)

file_name = "votes.csv"
if not os.path.exists(file_name):
    df = pd.DataFrame(columns=["name", "choice1", "choice2", "choice3"])
    df.to_csv(file_name, index=False)

tab = st.sidebar.selectbox("Виберіть вкладку", ["Голосування", "Адмін"])

if tab == "Голосування":
    st.title("Система експертного голосування")
    st.write("Введіть ім'я та оберіть **3 об'єкти**")

    name = st.text_input("Ваше ім'я")

    st.subheader("Виберіть 3 об'єкти")

    choice1 = st.selectbox("1", [obj["name"] for obj in objects], key="c1")
    choice2 = st.selectbox("2", [obj["name"] for obj in objects], key="c2")
    choice3 = st.selectbox("3", [obj["name"] for obj in objects], key="c3")

    if st.button("Проголосувати"):
        if name.strip() == "":
            st.error("Введіть ім'я")
        elif len({choice1, choice2, choice3}) < 3:
            st.error("Оберіть 3 різні об'єкти")
        else:
            new_vote = pd.DataFrame([[name, choice1, choice2, choice3]],
                                    columns=["name", "choice1", "choice2", "choice3"])
            df = pd.read_csv(file_name)
            df = pd.concat([df, new_vote], ignore_index=True)
            df.to_csv(file_name, index=False)
            st.success("Ваш голос збережено")
            st.info(f"Ви обрали: {choice1}, {choice2}, {choice3}")

    st.subheader("Об'єкти")
    cols = st.columns(4)
    for idx, obj in enumerate(objects):
        col = cols[idx % 4]
        try:
            image = Image.open(obj["img"])
            col.image(image, caption=obj["name"], use_column_width=True)
        except:
            col.write(obj["name"])

elif tab == "Адмін":
    st.title("Адмін")
    password = st.text_input("Введіть пароль", type="password")
    ADMIN_PASSWORD = "admin123"

    if password == ADMIN_PASSWORD:
        st.success("Доступ надано")
        df = pd.read_csv(file_name)

        if st.button("Очистити всі голоси"):
            df = pd.DataFrame(columns=["name", "choice1", "choice2", "choice3"])
            df.to_csv(file_name, index=False)
            st.success("Всі голоси видалено")

        if len(df) == 0:
            st.write("Поки що немає голосів")
        else:
            st.subheader("Протокол голосування")
            st.dataframe(df)

            scores = {obj["name"]: 0 for obj in objects}
            for _, row in df.iterrows():
                scores[row["choice1"]] += 3
                scores[row["choice2"]] += 2
                scores[row["choice3"]] += 1

            result = pd.DataFrame(list(scores.items()), columns=["Об'єкт", "Бали"])
            result = result.sort_values("Бали", ascending=False)

            st.subheader("Ранжування об'єктів")
            st.dataframe(result)

            fig, ax = plt.subplots()
            ax.bar(result["Об'єкт"], result["Бали"])
            plt.xticks(rotation=45)
            st.pyplot(fig)

        with open(file_name, "rb") as f:
            st.download_button(
                label="Завантажити протокол голосування",
                data=f,
                file_name="votes.csv",
                mime="text/csv"
            )
    elif password:
        st.error("Невірний пароль")