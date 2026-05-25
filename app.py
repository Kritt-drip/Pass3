import streamlit as st
import random

st.set_page_config(page_title="Генератор паролей", page_icon="🔐")
st.title("🔐 Генератор паролей")

password_length = st.slider(
    "Выберите длину пароля",
    min_value=4,
    max_value=32,
    value=12
)

st.subheader("Какие символы использовать?")
use_lowercase = st.checkbox("Строчные буквы (a-z)", value=True)
use_uppercase = st.checkbox("Заглавные буквы (A-Z)", value=True)
use_digits = st.checkbox("Цифры (0-9)", value=True)
use_symbols = st.checkbox("Специальные символы (!@#$% и т. д.)", value=True)

if st.button("Сгенерировать пароль 🎲"):
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits = "0123456789"
    symbols = "!@#$%^&*()_+-="

    all_characters = ""

    if use_lowercase:
        all_characters += lowercase
    if use_uppercase:
        all_characters += uppercase
    if use_digits:
        all_characters += digits
    if use_symbols:
        all_characters += symbols

    if not all_characters:
        st.error("Выберите хотя бы один тип символов для генерации пароля!")
    else:
        password = "".join(random.choice(all_characters) for _ in range(password_length))

        st.success("Пароль сгенерирован!")
        st.code(password)

        st.info(
            "Чтобы скопировать пароль, выделите текст в блоке выше и нажмите Ctrl+C (Windows) или Cmd+C (Mac) и вставьте его")

st.markdown("---")
st.write("Генератор создает пароли из выбранных вами наборов символов.")
st.write("Рекомендуется для надежности использовать все типы символов и длину не менее 12 символов.")