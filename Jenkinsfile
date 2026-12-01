pipeline {
    agent any

    environment {
        NET     = "stagenet-${BUILD_NUMBER}"
        STAGING = "web-staging-${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Package') {
            steps { bat 'docker build -t cicd-web:%BUILD_NUMBER% .' }
        }

        stage('Start Staging') {
            steps {
                bat '''
docker network create %NET%
docker run -d --name %STAGING% --network %NET% cicd-web:%BUILD_NUMBER%
ping -n 6 127.0.0.1 > nul
'''
            }
        }

        stage('Test') {
            steps {
                bat '''
docker build -t cicd-tests tests
if exist test-output rmdir /s /q test-output
mkdir test-output
docker run --rm --network %NET% -e BASE_URL=http://%STAGING% -v "%CD%\\test-output:/output" cicd-tests
'''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'test-output/results.xml'
                    archiveArtifacts artifacts: 'test-output/*.png', allowEmptyArchive: true
                }
            }
        }

        stage('Deploy') {
            steps {
                bat '''
docker rm -f live-site
docker run -d --name live-site -p 8083:80 cicd-web:%BUILD_NUMBER%
'''
            }
        }
    }

    post {
        always {
            bat '''
docker rm -f %STAGING%
docker network rm %NET%
exit /b 0
'''
        }
    }
}
