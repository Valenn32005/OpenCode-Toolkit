# language: es
Característica: Health del scaffold
  Para verificar que el proyecto base ejecuta Gradle, Spring Boot, Cucumber y JUnit
  Como docente o estudiante
  Quiero un escenario ejecutable mínimo

  Escenario: El backend responde ok
    Cuando consulto el endpoint de health
    Entonces recibo una respuesta ok
