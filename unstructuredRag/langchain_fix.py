# Fix for langchain debug attribute error
import langchain
if not hasattr(langchain, 'debug'):
    langchain.debug = False