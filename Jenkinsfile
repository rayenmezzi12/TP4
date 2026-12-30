pipeline {
    agent none
    stages {
        stage('Quality and tests') {
            agent { docker { image 'python:3.12-slim' } }
            steps {
                sh 'python -m venv .venv'
                sh '.venv/bin/pip install -r requirements-dev.txt'
                sh '.venv/bin/flake8 --exclude=.venv .'
                sh '.venv/bin/python -m pytest -v --junitxml=results.xml'
            }
            post {
                always {
                    junit 'results.xml'
                }
            }
        }
        stage('Image Docker') {
            agent any
            steps {
                sh 'docker build -t calc-api:${BUILD_NUMBER} .'
            }
        }
    }
    post {
        success {
            echo 'Pipeline succeeded'
        }
        failure {
            echo 'Pipeline failed'
        }
    }
}
