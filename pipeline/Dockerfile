FROM python:3.13.11-slim

#copy uv from the binary file to the bin file
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

#current directory
WORKDIR /code

# Add virtual environment to PATH so we can use installed packages
ENV PATH="/code/.venv/bin:$PATH"


#copy the pyproject.toml .python-version uv.lock which uv created to the current directory
COPY pyproject.toml .python-version uv.lock ./

#runs the dependencies inside the uv.lock file
RUN uv sync --locked


# RUN pip install pandas pyarrow



#copy pipeline from the host system to the "." docker image
COPY pipeline.py .

ENTRYPOINT ["python", "pipeline.py"]


