# from dotenv import load_dotenv
# load_dotenv()

# from langchain_openai import OpenAI
# llm = OpenAI()
# result = llm.invoke("너는 어떤 동물을 좋아하니?")
# print(result)

from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4.1-mini")
import streamlit as st

# result = llm.invoke("내가 좋아하는 동물은 고양이다, 너는 어떤 동물을 좋아하니?")
# print(result.content)

st.title('인공지능 감사사례 검색기')

content = st.text_input("검색할 감사사례를 입력하세요.")

if st.button("검색"):
    with st.spinner("감사사례 검색중...", show_time=True):
    
        result = llm.invoke(f"다음 사례를 주제로 감사사례를 조사해줘: {content}")
        st.write(result.content) 