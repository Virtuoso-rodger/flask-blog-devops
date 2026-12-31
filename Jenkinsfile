pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps {
        git branch: 'main', url: 'https://github.com/Virtuoso-rodger/flask-blog-devops.git'
      }
    }
    stage('Verify Repo') {
      steps {
        sh 'ls -la'
      }
    }
  }
}
