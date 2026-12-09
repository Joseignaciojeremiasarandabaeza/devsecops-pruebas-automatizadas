pipeline {
         agent any
         environment {
             APP_NAME = "flask-vulnerable"
             SONAR_HOST = "http://sonarqube:9000"
             SONAR_TOKEN = credentials('sonarqube-token') // Configurar en Jenkins Credentials
         }
         stages {
             stage('Build') {
                 steps {
                     echo 'Construyendo imagen Docker de la aplicación...'
                     sh 'docker build -t ${APP_NAME}:latest .'
                 }
             }
             stage('Test') {
                 steps {
                     echo 'Verificando sintaxis de Python...'
                     sh 'python3 -m py_compile app.py'
                 }
             }
             stage('Analyze (SonarQube)') {
                 steps {
                     echo 'Ejecutando análisis estático SAST con SonarQube...'
                     sh '''
                         docker run --rm --network devsecops-net \
                         -v "${WORKSPACE}:/usr/src" \
                         sonarsource/sonar-scanner-cli \
                         -Dsonar.projectKey=proyecto-devsecops \
                         -Dsonar.sources=. \
                         -Dsonar.host.url=${SONAR_HOST} \
                         -Dsonar.token=${SONAR_TOKEN}
                     '''
                 }
             }
             stage('Deploy') {
                 steps {
                     echo 'Desplegando aplicación en contenedor temporal...'
                     sh '''
                         docker rm -f ${APP_NAME} || true
                         docker run -d --name ${APP_NAME} --network devsecops-net -p 5000:5000 ${APP_NAME}:latest
                         sleep 5
                     '''
                 }
             }
             stage('Security Test (SCA & DAST)') {
                 steps {
                     echo '1. Ejecutando OWASP Dependency-Check (SCA)...'
                     dependencyCheck additionalArguments: '--format HTML --format XML --scan .', odcInstallation: 'Dependency-Check'
                     
                     echo '2. Ejecutando OWASP ZAP Baseline Scan (DAST)...'
                     sh '''
                         docker run --rm --network devsecops-net \
                         -v "${WORKSPACE}:/zap/wrk:rw" \
                         ghcr.io/zaproxy/zaproxy:stable \
                         zap-baseline.py -t http://${APP_NAME}:5000/hello?name=TEST -r zap-report.html || true
                     '''
                 }
             }
         }
         post {
             always {
                 archiveArtifacts artifacts: 'zap-report.html, dependency-check-report.html', allowEmptyArchive: true
             }
         }
     }