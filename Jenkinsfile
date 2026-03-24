// Jenkinsfile – Sub Task 5
// Declarative Pipeline to install dependencies and run Selenium tests

pipeline {
    agent any

    environment {
        // Path where the project lives on the Jenkins agent
        PROJECT_DIR = "${WORKSPACE}"
    }

    stages {

        stage('Checkout') {
            steps {
                echo '--- Checking out source code ---'
                // If using a GitHub repo, Jenkins SCM config handles this.
                // For local folder, files are already in WORKSPACE.
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                echo '--- Setting up Python virtual environment ---'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install selenium pytest
                '''
            }
        }

        stage('Run Selenium Tests') {
            steps {
                echo '--- Running Selenium test cases ---'
                sh '''
                    . venv/bin/activate
                    python -m pytest tests/test_feedback_form.py -v \
                        --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    // Publish JUnit test results in Jenkins UI
                    junit 'test-results.xml'
                }
            }
        }
    }

    post {
        success {
            echo '✅ Build SUCCESSFUL – All Selenium tests passed!'
        }
        failure {
            echo '❌ Build FAILED – Check test-results.xml for details.'
        }
    }
}
