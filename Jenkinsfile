pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo '=== Iniciando etapa de Build ==='
                sh 'python3 -m py_compile app.py'
                echo 'Compilación de bytecode completada sin errores.'
            }
        }

        stage('Test') {
            steps {
                echo '=== Iniciando etapa de Test ==='
                sh 'python3 -m unittest test_app.py'
                echo 'Pruebas unitarias superadas exitosamente.'
            }
        }

        stage('Deploy') {
            steps {
                echo '=== Iniciando etapa de Deploy (Entorno de Prueba) ==='
                sh '''
                    mkdir -p /tmp/entorno_pruebas
                    cp app.py /tmp/entorno_pruebas/
                    python3 /tmp/entorno_pruebas/app.py
                '''
                echo 'Despliegue en entorno de prueba finalizado.'
            }
        }
    }

    post {
        success {
            echo 'Pipeline ejecutado correctamente de principio a fin.'
        }
        failure {
            echo 'El pipeline falló en alguna de las etapas.'
        }
    }
}
