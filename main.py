import streamlit as st
# from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# load_dotenv()

# LLM 체인 구성
llm = init_chat_model("gpt-4o-mini", model_provider="openai")
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "당신은 시인입니다. 주어진 주제에 대해 아름다운 시를 써주세요."),
    ("human", "{input}"),
])
chain = prompt_template | llm | StrOutputParser()

# 제목
st.title("인공지능 시인")

# 시 주제 입력 필드
st.text("시의 주제를 제시해주세요")
subject = st.text_input(label="시의 주제", label_visibility="collapsed")
st.write(f"입력된 시의 주제: {subject}")

# 시 작성 요청 버튼
if st.button("시 작성 요청하기"):
    if subject:
        with st.spinner("시를 작성하고 있습니다..."):
            result = chain.invoke({"input": subject})
        st.write(result)
    else:
        st.warning("시의 주제를 입력해주세요.")
