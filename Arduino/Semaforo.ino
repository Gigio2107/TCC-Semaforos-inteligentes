#define LED_VERDE    2    // Ajuste GPIO conforme ligado (por exemplo: D2)
#define LED_AMARELO  3    // Ajuste GPIO conforme ligado (por exemplo: D3)
#define LED_VERMELHO 4    // Ajuste GPIO conforme ligado (por exemplo: D4)

void setup() {
  Serial.begin(9600);

  pinMode(LED_VERDE, OUTPUT);
  pinMode(LED_AMARELO, OUTPUT);
  pinMode(LED_VERMELHO, OUTPUT);

  digitalWrite(LED_VERDE, LOW);
  digitalWrite(LED_AMARELO, LOW);
  digitalWrite(LED_VERMELHO, LOW);
}

void loop() {
  if (Serial.available() > 0) {
    String comando = Serial.readStringUntil('\n');
    comando.trim();

    if (comando.startsWith("vermelho-")) {
      int tempo = comando.substring(9).toInt();
      digitalWrite(LED_VERDE, LOW);
      digitalWrite(LED_AMARELO, LOW);
      digitalWrite(LED_VERMELHO, HIGH);
      delay(tempo * 1000);
      digitalWrite(LED_VERMELHO, LOW);
      return;
    }
    if (comando.startsWith("verde-")) {
      int tempo = comando.substring(6).toInt();
      digitalWrite(LED_VERMELHO, LOW);
      digitalWrite(LED_AMARELO, LOW);
      digitalWrite(LED_VERDE, HIGH);
      delay(tempo * 1000);
      digitalWrite(LED_VERDE, LOW);
      return;
    }
    if (comando.startsWith("amarelo-")) {
      int tempo = comando.substring(8).toInt();
      digitalWrite(LED_VERDE, LOW);
      digitalWrite(LED_VERMELHO, LOW);
      digitalWrite(LED_AMARELO, HIGH);
      delay(tempo * 1000);
      digitalWrite(LED_AMARELO, LOW);
      return;
    }
  }
}