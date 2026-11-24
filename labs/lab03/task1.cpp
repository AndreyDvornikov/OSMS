#include <bitset>
#include <iomanip>
#include <iostream>
#include <string>

std::bitset<31> Gold(std::bitset<5> X, std::bitset<5> Y, int N) {
  std::bitset<31> result;
  bool bX, bY;
  for (int i = 0; i < N; ++i) {
    result[N - i - 1] = X[0] ^ Y[0];
    bX = X[1] ^ X[0];
    bY = Y[3] ^ Y[0];
    X >>= 1;
    Y >>= 1;
    X[4] = bX;
    Y[4] = bY;
  }
  return result;
}

int akf(std::bitset<31> gold, int k) {
  int sum = 0;
  for (int i = 0; i < 31; i++) {
    sum += (gold[i] == gold[(i + k) % 31]) ? 1 : -1;
  }
  return sum;
}

int vkf(std::bitset<31> gold, std::bitset<31> g2, int k) {
  int sum = 0;
  for (int i = 0; i < 31; i++) {
    sum += (gold[i] == g2[(i + k) % 31]) ? 1 : -1;
  }
  return sum;
}

bool check_bal(std::bitset<31> gold) {
  int ones = 0;
  for (int i = 0; i < 31; ++i)
    ones += gold[i];

  int zeros = 31 - ones;

  return ones == (31 + 1) / 2 && zeros == (31 - 1) / 2;
}

bool check_balance(std::bitset<31> gold) {
  int ones = 0;
  for (int i = 0; i < 31; i++) {
    if (gold[i])
      ones++;
  }
  return ones == 16;
}

bool check_cycle(std::bitset<31> gold) {
  for (int p = 1; p < 31; p++) {
    bool same = true;
    for (int i = 0; i < 31; i++) {
      if (gold[i] != gold[(i + p) % 31]) {
        same = false;
        break;
      }
    }
    if (same)
      return false;
  }
  return true;
}

bool check_acf(std::bitset<31> gold) {
  if (akf(gold, 0) != 31)
    return false;
  for (int k = 1; k < 31; k++) {
    if (akf(gold, k) < 0.3)
      return false;
  }
  return true;
}

bool check_pn(std::bitset<31> gold) {
  std::cout << "Баланс: " << check_balance(gold) << std::endl;
  std::cout << "Цикличность: " << check_cycle(gold) << std::endl;
  std::cout << "Автокорреляция: " << check_acf(gold) << std::endl;
  return check_balance(gold) && check_cycle(gold) && check_acf(gold);
}
int main() {
  std::bitset<5> regX(0b01000);
  std::bitset<5> regY(0b01111);
  int N = 31;
  std::bitset<31> GSeq = Gold(regX, regY, N);
  std::bitset<5> regX2(0b01001);
  std::bitset<5> regY2(0b01010);
  std::bitset<31> G2 = Gold(regX2, regY2, N);

  std::string s = GSeq.to_string();

  std::cout << GSeq << std::endl << std::endl;

  std::cout << " Сдвиг | ";
  for (int i = 1; i <= 31; ++i) {
    std::cout << std::setw(2) << std::setfill('0') << i << " | ";
  }
  std::cout << "Автокорреляция" << std::endl;

  std::cout << std::string(178, '-') << std::endl;

  for (int k = 0; k < 31; ++k) {
    std::cout << std::setfill(' ') << std::setw(5) << k << "  | ";
    for (int i = 0; i < 31; ++i) {
      std::cout << " " << s[(i - k + 310) % 31] << " | ";
    }
    int val = akf(GSeq, k);
    if (val == 31) {
      std::cout << std::setw(14) << "1" << std::endl;
    } else {
      std::string frac = std::to_string(val) + "/31";
      std::cout << std::setw(14) << frac << std::endl;
    }
  }

  std::cout << std::endl << "=== ВКФ ===" << std::endl;
  for (int k = 0; k < 31; ++k) {
    std::cout << "k = " << std::setw(2) << k << " : " << vkf(GSeq, G2, k)
              << "/31" << std::endl;
  }
  std::cout << std::endl << "=== 1 Последовательность ===" << std::endl;

  if (check_pn(GSeq))
    std::cout << "Последовательность псевдослучайна!" << std::endl;
  else
    std::cout << "Последовательность не псевдослучайна!" << std::endl;

  std::cout << std::endl << "=== 2 Последовательность ===" << std::endl;
  if (check_pn(G2))
    std::cout << "Последовательность псевдослучайна!" << std::endl;
  else
    std::cout << "Последовательность не псевдослучайна!" << std::endl;
}
