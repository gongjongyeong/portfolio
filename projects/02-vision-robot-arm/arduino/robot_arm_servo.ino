#include <Servo.h>

Servo base, arm1, arm2, grip;

const int pinBase = 4;
const int pinArm1 = 5;
const int pinArm2 = 6;
const int pinGrip = 7;

float currBase = 90, currArm1 = 90, currArm2 = 90, currGrip = 5;
float targetBase = 90, targetArm1 = 90, targetArm2 = 90, targetGrip = 5;

// ⭐️ [핵심] 관절별 독립 속도 제어 (Kp 값이 클수록 빠릅니다)
float Kp_Base = 0.08; // 좌우 회전은 약간 묵직하게 (안정감)
float Kp_Arm = 0.18;  // 위아래 움직임은 더 빠르게 (반응성 UP)
float Kp_Grip = 0.3;  // 집게는 즉각적으로 (신속함)

void setup() {
  Serial.begin(9600);
  base.attach(pinBase);
  arm1.attach(pinArm1);
  arm2.attach(pinArm2);
  grip.attach(pinGrip);
  
  for(int i = 0; i <= 100; i++) {
    base.write(90);
    arm1.write(90);
    arm2.write(90);
    grip.write(5);
    delay(15);
  }
}

void loop() {
  if (Serial.available() > 0) {
    String data = Serial.readStringUntil('\n');
    
    int comma1 = data.indexOf(',');
    int comma2 = data.indexOf(',', comma1 + 1);
    int comma3 = data.indexOf(',', comma2 + 1);
    
    if(comma1 > 0 && comma2 > 0 && comma3 > 0) {
      targetBase = data.substring(0, comma1).toInt();
      targetArm1 = data.substring(comma1 + 1, comma2).toInt();
      targetArm2 = data.substring(comma2 + 1, comma3).toInt();
      targetGrip = data.substring(comma3 + 1).toInt();
      
      targetBase = constrain(targetBase, 0, 180);
      targetArm1 = constrain(targetArm1, 30, 120);
      targetArm2 = constrain(targetArm2, 30, 120);
      targetGrip = constrain(targetGrip, 5, 50);
    }
  }

  // 각 관절마다 다른 속도(Kp) 적용
  if(abs(targetBase - currBase) > 1.0) currBase += (targetBase - currBase) * Kp_Base;
  if(abs(targetArm1 - currArm1) > 1.0) currArm1 += (targetArm1 - currArm1) * Kp_Arm;
  if(abs(targetArm2 - currArm2) > 1.0) currArm2 += (targetArm2 - currArm2) * Kp_Arm;
  if(abs(targetGrip - currGrip) > 1.0) currGrip += (targetGrip - currGrip) * Kp_Grip;

  base.write(currBase);
  arm1.write(currArm1);
  arm2.write(currArm2);
  grip.write(currGrip);
  
  delay(10); // 모터 업데이트 주기 단축 (더 빠르고 부드럽게)
}
