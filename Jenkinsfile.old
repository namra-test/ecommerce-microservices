pipeline {
    agent any

    environment {
        COMPOSE_PROJECT_NAME = "ecommerce"
    }

    stages {
        stage("Cehckout") {
            steps {
                checkout scm
            }
        }

        stage("Test") {
            steps {
                echo 'Running app Test cases...'

                sh '''
                    python3 -m compileall \
                        services/user-service/app \
                        services/product-service/app
                '''
            }
        }

        stage("Build User Service") {
            steps {
                sh '''
                    docker compose build
                '''
            }
        }

        stage("Deploy") {
            steps {
                sh '''
                    docker compose up -d --remove-orphans
                '''
            }
        }

        stage("verify") {
            steps {
                sh '''
                    sleep 5

                    docker compose ps

                    curl --fail http://localhost:3000/health

                    curl --fail http://localhost:3000/api/users

                    curl --fail http://localhost:3000/api/products
                '''
            }
        }
    }
    post {
        success {
            echo "Deployment completed successfully!"
        }
        failure {
            echo "Deployment failed."
        }
    }
}