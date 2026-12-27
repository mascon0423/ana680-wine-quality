# ANA 680 · Assignment 5 · Wine quality
Douglas Bobeck

## Problem 1
Open [the application notebook](01_Wine_App.ipynb). It trains a linear regression, evaluates a fixed holdout and exercises the Flask form. Render hosts the Docker image in place of Heroku under the course hosting flexibility. GitHub Actions tests the image on pushes. Render rebuilds from main. The application fits the same deterministic model at startup and requires no credentials.

## Problem 2
Open [the SageMaker notebook](02_SageMaker.ipynb) in a Docker-enabled SageMaker environment. Part A runs directly in the Python kernel. Part B builds and runs the training code in a separate Docker container. Both evaluate the same wines. The notebook compares every prediction and tests the web app. A local execution verifies portability only. Check the printed environment before reporting AWS execution.

## Reproduce
Use Python 3.12, Docker and a Jupyter kernel with the dependencies below. Run notebooks from the repository root. For local verification:

```sh
python -m pip install -r requirements.txt
python -m unittest
docker build -t ana680-wine .
docker run --rm -p 8080:8080 ana680-wine
```

Open http://localhost:8080 and submit the displayed sample (6.51/10). The app limits inputs to training ranges and clips displayed scores to 0–10. Metrics use unmodified regression outputs. To roll back, redeploy the last passing commit.

## Data
Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). [Wine Quality](https://doi.org/10.24432/C56S3T). UCI Machine Learning Repository. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original red and white CSVs included unchanged. The model uses all 11 chemical measurements. To prevent identical inputs crossing splits, the analysis keeps the first observation per chemistry profile, including when ratings differ. This changes the sample weighting. The 80/20 split uses seed 42.
