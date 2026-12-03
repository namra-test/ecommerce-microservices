pipeline {

    agent any

    environment {
        IMAGE_NAME = "namra-ecomm-user-service"
        CONTAINER_NAME = "user_service"
        LOG_PATH = "/home/namra_jariwala/container-logs"
        IMAGE_TAR = "/home/jenkins/tmp-container/user-service-image.tar"
        REMOTE_IMAGE_TAR = "/home/namra_jariwala/deploy/images/user-service-image.tar"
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
                docker ps
                '''
            }
        }

        stage("Build n Export Image") {
            steps {
                sh '''
                mkdir -p /home/jenkins/tmp-container

                docker build \
                    -t ${IMAGE_NAME}:${CONTAINER_NAME} \
                    ./services/user-service

                docker save \
                    -o ${IMAGE_TAR} \
                    ${IMAGE_NAME}:${CONTAINER_NAME}
                '''
            }
        }

        stage("Deploy") {
            steps {

                sshPublisher(
                    publishers: [
                        sshPublisherDesc(
                            configName: 'namra-server',
                            transfers: [
                                sshTransfer(
                                    sourceFiles: "${IMAGE_TAR}",
                                    remoteDirectory: "deploy/images",
                                    execCommand: """
                                    mkdir -p /home/namra_jariwala/deploy/images
                                    mkdir -p ${LOG_PATH}

                                    docker load -i ${REMOTE_IMAGE_TAR}

                                    docker stop ${CONTAINER_NAME} || true

                                    docker rm ${CONTAINER_NAME} || true

                                    docker run -d \
                                      --name ${CONTAINER_NAME} \
                                      --restart unless-stopped \
                                      -p 8001:8001 \
                                      -v ${LOG_PATH}:/app/logs \
                                      ${IMAGE_NAME}:${CONTAINER_NAME}
                                    """
                                )

                            ],
                            verbose: true
                        )
                    ]
                )
            }
        }

        stage("Helth Check") {
            steps {

                sshPublisher(
                    publishers: [
                        sshPublisherDesc(
                            configName: 'namra-server',
                            transfers: [
                                sshTransfer(
                                    execCommand: """
                                    sleep 10
                                    curl -f http://localhost:8001/health
                                    """
                                )
                            ]
                        )
                    ]
                )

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