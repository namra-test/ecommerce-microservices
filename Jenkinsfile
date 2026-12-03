pipeline {

    agent any

    environment {
        IMAGE_NAME = "namra-ecomm-user-service"
        CONTAINER_NAME = "user_service"
        LOG_PATH = "/home/namra_jariwala/container-logs"
    }

    stages {

        stage("Checkout") {
            steps {
                checkout scm
            }
        }

        stage("Check container") {
            steps {
                sh '''
                docekr ps
                '''
            }
        }

        stage("Build Image") {
            steps {
                sh '''
                docker build \
                -t ${IMAGE_NAME}:${CONTAINER_NAME} \
                ./services/user-service
                '''
            }
        }

        stage("Deploy") {
            steps {
                sh '''
                docekr stop ${CONTAINER_NAME} || true
                docker rm ${CONTAINER_NAME} || true

                docker run -d \
                --name ${CONTAINER_NAME} \
                -p 8001:8001 \
                -v ${LOG_PATH}:/app/logs \
                ${IMAGE_NAME}:${CONTAINER_NAME}
                '''
            }
        }

        stage("Helth Check") {
            steps {
                sh '''
                # waiting for service up
                sleep 10

                curl -f http://localhost:8001/health
                '''
            }
        }
    }
    post {
        success {
            echo "========pipeline executed successfully ========"
        }
        failure {
            echo "========pipeline execution failed========"
        }
    }
}