class Researcher:
    
    def __init__(self, name, researcher_id):
        self.name = name
        self.researcher_id = researcher_id


class Dataset:

    def __init__(self, name, file_path, number_of_records):
        self.name = name
        self.file_path = file_path
        self.number_of_records = number_of_records


class Experiment:

    def __init__(self, experiment_name, model_name):
        self.experiment_name = experiment_name
        self.model_name = model_name


class DataScienceProject:

    def __init__(self, project_name):
        self.project_name = project_name
        self.researchers = []
        self.datasets = []
        self.experiments = []

    def add_researcher(self, researcher):
        self.researchers.append(researcher)

    def add_dataset(self, dataset):
        self.datasets.append(dataset)

    def add_experiment(self, experiment_name, model_name):

        experiment = Experiment(
            experiment_name, model_name
        )

        self.experiments.append(experiment)

    def show_project_summary(self):

        print("===== Project Summary =====")
        print("Project:", self.project_name)

        print("\nResearchers:")

        for researcher in self.researchers:
            print(
                researcher.researcher_id,
                researcher.name
            )

        print("\nDatasets:")

        for dataset in self.datasets:
            print("Name:", dataset.name)
            print("File Path:", dataset.file_path)
            print("Records:", dataset.number_of_records)

        print("\nExperiments:")

        for experiment in self.experiments:
            print("Experiment:", experiment.experiment_name)
            print("Model:", experiment.model_name)

        print("\nTotal Researchers:", len(self.researchers))
        print("Total Datasets:", len(self.datasets))
        print("Total Experiments:", len(self.experiments))


# Create researchers
r1 = Researcher("Soocheata", "R001")
r2 = Researcher("Danisa", "R002")

# Create dataset
d1 = Dataset(
    "Medical Insurance",
    "insurance.csv",
    1338
)

# Create project
project = DataScienceProject(
    "Medical Insurance Cost Prediction"
)

# Add researchers
project.add_researcher(r1)
project.add_researcher(r2)

# Add dataset
project.add_dataset(d1)

# Create experiments
project.add_experiment(
    "Insurance Cost Prediction",
    "Linear Regression"
)

project.add_experiment(
    "Model Comparison",
    "Decision Tree"
)

# Display project summary
project.show_project_summary()