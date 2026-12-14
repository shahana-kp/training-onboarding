pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build & Test') {
            steps {
                sh 'pip install -r requirements.txt'
                sh 'python -m py_compile app.py'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t training-app .'
            }
        }

        stage('Push to ECR') {
            steps {
                echo 'Push Docker image to Amazon ECR'
            }
        }

        stage('Deploy to ECS') {
            steps {
                echo 'Deploy application to Amazon ECS'
            }
        }
    }
}