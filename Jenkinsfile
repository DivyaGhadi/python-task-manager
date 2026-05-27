pipeline {
    agent any

    stages {

        stage('Clone') {
            steps {
                echo 'Code Cloned'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t python-task-manager .'
            }
        }

        stage('Remove Old Container') {
            steps {
                bat 'docker rm -f python-task-manager-container || exit 0'
            }
        }

        stage('Run Container') {
            steps {
                bat 'docker run -d -p 5000:5000 --name python-task-manager-container python-task-manager'
            }
        }

    }

    post {
        success {
            echo 'Pipeline Success'
        }

        failure {
            echo 'Pipeline Failed'
        }
    }
}