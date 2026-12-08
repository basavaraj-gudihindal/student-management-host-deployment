
pipeline {
    agent any

    environment {
        APP_SERVER = 'root@192.168.226.109'
        APP_PATH = '/var/www/studentapp'
        SSH_KEY = '/var/lib/jenkins/.ssh/id_rsa'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate Files') {
            steps {
                sh '''
                    test -f backend/app.py
                    test -f backend/requirements.txt
                    test -f frontend/index.html
                    test -f db/init.sql
                    test -f deploy/demoapp.service
                    test -f deploy/nginx-demoapp.conf
                '''
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    set -e

                    tar czf /tmp/student-app.tar.gz \
                        frontend backend db deploy

                    scp -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=no \
                        /tmp/student-app.tar.gz \
                        "$APP_SERVER:/tmp/student-app.tar.gz"

                    ssh -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=no \
                        "$APP_SERVER" \
                        "mkdir -p '$APP_PATH' &&
                         tar xzf /tmp/student-app.tar.gz -C '$APP_PATH' &&
                         python3 -m venv '$APP_PATH/venv' &&
                         '$APP_PATH/venv/bin/pip' install -r '$APP_PATH/backend/requirements.txt' &&
                         install -m 644 '$APP_PATH/deploy/demoapp.service' /etc/systemd/system/studentapp.service &&
                         install -m 644 '$APP_PATH/deploy/nginx-demoapp.conf' /etc/nginx/conf.d/studentapp.conf &&
                         systemctl daemon-reload &&
                         nginx -t &&
                         systemctl enable studentapp &&
                         systemctl restart studentapp &&
                         systemctl reload nginx"
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    ssh -i "$SSH_KEY" \
                        -o StrictHostKeyChecking=no \
                        "$APP_SERVER" \
                        "curl -fsS http://127.0.0.1:5000/health"

                    curl -fsS http://192.168.226.109/health
                '''
            }
        }
    }

    post {
        success {
            echo 'Student Management application deployed successfully!'
        }
        failure {
            echo 'Deployment failed. Check the Jenkins console output.'
        }
    }
}
