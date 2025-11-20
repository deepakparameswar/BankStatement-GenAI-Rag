Conda cmd to run the project:
1. conda create -p venv python==3.12
2. conda activate venv/ or conda activate <project folder name>
3. conda install -c conda-forge jupyter jupyterlab notebook
4. pip install langchain langgraph chromadb langchain-chroma langchain-community

Note: If pip fails with long path errors, enable Windows Long Path support:
- Run as Admin: reg add "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem" /v "LongPathsEnabled" /t REG_DWORD /d 1 /f
- Restart computer


Create .env file with bellow properties to make the project run
GROQ_API_KEY=""
HF_TOKEN=""