pipeline {
    agent any

    stages {

        stage('Clone') {
            steps {
                git 'https://github.com/Swathisr21/code-astra-sentry.git'
            }
        }

        stage('Build Docker') {
            steps {
                sh 'docker build -t codeastra-backend ./backend'
            }
        }

        stage('Stop Old Container') {
            steps {
                sh '''
                docker stop codeastra || true
                docker rm codeastra || true
                '''
            }
        }

        stage('Run New Container') {
            steps {
                sh '''
                docker run -d -p 8000:8000 \
                --name codeastra \
                codeastra-backend
                '''
            }
        }
    }
}