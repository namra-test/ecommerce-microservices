pipeline {

    agent any

    environment {
        IMAGE_NAME = "namra-ecomm-user-service"
        CONTAINER_NAME = "user_service"
        LOG_PATH = "/home/namra_jariwala/container-logs"
        IMAGE_TAR = "/home/jenkins/tmp-container/user-service-image.tar"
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
                [ -d "/home/jenkins/tmp-container/" ] && echo "repo found" || mkdir /home/jenkins/tmp-container
                docker build -t ${IMAGE_NAME}:${CONTAINER_NAME} ./services/user-service
                docker save -o ${IMAGE_TAR} ${IMAGE_NAME}:${CONTAINER_NAME}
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
                                    remoteDirectory: "${LOG_PATH}",
                                    execCommand: """
                                        docker load -i ${IMAGE_TAR}
                                        docker stop ${CONTAINER_NAME} || true \\
                                        docker rm ${CONTAINER_NAME} || true \\
                                        docker run -d \
                                        --name ${CONTAINER_NAME} \\
                                        -p 8001:8001 \\
                                        -v ${LOG_PATH}:/app/logs \\
                                        ${IMAGE_NAME}:${CONTAINER_NAME}
                                        # if want to clean up do this
                                        # rm -f /home/namra_jariwala/deploy/images/${IMAGE_TAR}
                                    """
                                ),
                                // if send code
                                sshTransfer(
                                    sourceFiles: "services/user-service/**",
                                    removePrefix: "services/user-service/",
                                    remoteDirectory: "deploy/user-service-code",
                                    excludes: "**/node_modules/**, **/.git/**, **/__pycache__/**"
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
                sh '''
                # waiting for service up
                sleep 10

                ## remote server url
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