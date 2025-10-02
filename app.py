from langchain.prompts import PromptTemplate
from langchain_groq import ChatGroq
import validators
import streamlit as st
from langchain.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import YoutubeLoader, UnstructuredURLLoader

# Set up the Streamlit page
st.set_page_config(page_title="Langchain: Summarize Text From YT or Website", page_icon="🦜")
st.title("🦜 Langchain: Summarize Text From YT or Website")
st.subheader("Summarize URL")

# Sidebar for API key input
with st.sidebar:
    groq_api_key = st.text_input("Groq API key", value='', type='password')

# Main input for the URL
generic_url = st.text_input("URL", label_visibility="collapsed")

# Summarize button logic
if st.button("Summarize the content from YT or Website"):
    # 1. Validate inputs
    if not groq_api_key.strip() or not generic_url.strip():
        st.error("Please provide the Groq API key and a URL to get started.")
    elif not validators.url(generic_url):
        st.error("Please enter a valid URL (YouTube or a website).")
    else:
        try:
            with st.spinner("Processing..."):
                # 2. Initialize the LLM (only after validation)
                # Change this line again
                llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=groq_api_key)

                # 3. Load the appropriate document loader
                if "youtube.com" in generic_url:
                    loader = YoutubeLoader.from_youtube_url(generic_url, add_video_info=False)
                else:
                    loader = UnstructuredURLLoader(
                        urls=[generic_url],
                        ssl_verify=False,
                        headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_5_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"}
                    )
                
                # 4. Load the documents and define the prompt
                docs = loader.load()
                
                prompt_template = '''
                Provide a summary of the following content in 300 words:
                Content: {text}
                '''
                prompt = PromptTemplate(template=prompt_template, input_variables=['text'])

                # 5. Create and run the summarization chain
                chain = load_summarize_chain(llm, chain_type="stuff", prompt=prompt)
                
                # Use invoke() instead of the deprecated run()
                output_summary = chain.invoke({"input_documents": docs})

                # Display the result
                st.success(output_summary['output_text'])
        except Exception as e:
            st.exception(f"An error occurred: {e}")