#include <bitset>
#include <iostream>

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

int main() {
  std::bitset<5> regX(0b01000);
  std::bitset<5> regY(0b01111);
  int N = 31;
  std::bitset<31> GSeq = Gold(regX, regY, N);
  std::cout << GSeq << std::endl;
}
