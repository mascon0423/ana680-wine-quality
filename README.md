# ANA 680 · Assignment 5 · Wine quality
Douglas Bobeck

## Problem 1
[Use the live app](https://ana680-wine-mascon0423.onrender.com/) or open [the application notebook](01_Wine_App.ipynb). It trains a linear regression, evaluates a fixed holdout and exercises the Flask form. Render hosts the Docker image in place of Heroku under the course hosting flexibility. GitHub Actions tests the image on pushes. Render independently rebuilds from main. The application fits the same deterministic model at startup and requires no credentials.

## Problem 2
Open [the SageMaker notebook](02_SageMaker.ipynb) in a Docker-enabled SageMaker environment. Part A runs directly in the Python kernel. Part B builds and runs the training code in a separate Docker container. Both evaluate the same wines. The notebook compares every prediction and tests the web app. Both parts ran on an Amazon SageMaker AI ml.t3.medium notebook instance in Ohio, with a Python 3.12 kernel and standard Docker. The 1,064 predictions agreed exactly. The application routes were tested in both environments. The live deployment is on Render.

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

## Verification notes
The first local image inherited restrictive CSV file permissions. Changing both CSVs to mode 0644 allowed the unprivileged worker to read them. The initial GitHub [smoke test](https://github.com/mascon0423/ana680-wine-quality/actions/runs/52182926566) returned curl error 56 during startup. The check now retries transient connection resets. The public service returned HTTP 200 for the example and HTTP 400 for an out-of-range pH.

The course names SageMaker Studio Lab. AWS [closed new Studio Lab registrations](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-lab.html), so I used an Amazon SageMaker AI notebook instance with Docker available. This is a different AWS notebook environment. I used no separate managed training job or persistent SageMaker endpoint. For reproduction on a notebook instance with Docker, install requirements.txt, open the notebook from the repository root and run all cells. Stop the instance after exporting results to avoid continuing charges.
