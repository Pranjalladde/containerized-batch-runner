FROM python:3.12-slim
WORKDIR /app
#t tells Docker which directory to use inside the container for subsequent instructions.
#uture commands such as COPY, RUN, and CMD will work relative to this directory unless specified otherwise."""

COPY . .
#First . — Source: all files and folders from your project build context.
#second . — Destination: the current working directory inside the container, which is /app.'''

CMD ["python", "-m", "app.main"]
#CMD specifies the default command Docker executes when starting a container.
# python — Runs the Python interpreter.
#-m — Runs a Python module.
# app.main — Executes your main.py inside the app package'''