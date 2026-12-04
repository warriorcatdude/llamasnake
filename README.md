llamasnake is just like a thing i made for fun because a wanted a convenient way to run LLM's locally.

windows support is unknown

Note: the "openai" python module is needed.

Install guide:

Note: an Ollama account is not needed.

    Ollama.
Run the official install script: curl -fsSL https://ollama.com/install.sh | sh

Then install a model by running: ollama run llama3.1:latest

Exit the prompt with '/bye'.

    Python.

Assuming python3 is already installed, run these commands in your home directory.

Create the virtual environment with: python3 -m venv myvenv (if you have a venv that should work too.)

Enter the virtual environment with: source ~/myvenv/bin/activate (add .fish at the end for fish terminals.)

Install the dependencies with: pip install openai

    Execution.

Execute llamasnake by entering your venv and running "python3 llamasnake.py".

Quick troubleshooting tips:

If llamasnake crashes when you try to prompt, run "systemctl disable --now ollama", then run "ollama serve" in a separate terminal and try again.
