
const int rainSensor = A1;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int rainValue = analogRead(rainSensor);

  Serial.print("Rain Sensor Value: ");
  Serial.println(rainValue);

  delay(1000);
}
