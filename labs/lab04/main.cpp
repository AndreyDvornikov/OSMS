#include <bitset>
#include <iostream>

template <size_t N> auto TX(std::bitset<N> primary, std::bitset<N> G) {
  auto rem = primary;
  for (int i = N - 1; i >= 7; i--) {
    if (rem[i]) {
      rem = rem ^ (G << (i - 7));
    }
  }
  return rem;
}

template <size_t N> void RX(std::bitset<N> tx, std::bitset<N> G) {
  auto rx_p = TX(tx, G);
  std::cout << rx_p << std::endl;
  if (rx_p != 0b0) {
    std::cout << "Ошибка!" << std::endl;
  } else {
    std::cout << "Ошибки нет." << std::endl;
  }
}

int main() {
  int N = 31;
  std::bitset<38> primary = 0b11000110111010100001001011001110000000;
  std::bitset<38> G = 0b10111011;

  auto rem = TX(primary, G);

  auto tx_p = primary ^ rem;
  std::cout << "TX-последовательность: " << std::endl;
  std::cout << tx_p << std::endl;
  std::cout << "RX-последовательность и проверка: " << std::endl;
  RX(tx_p, G);

  auto bad_p = tx_p;
  bad_p.flip(12);
  std::cout << "RX-последовательность с ошибкой в TX:" << std::endl;
  RX(bad_p, G);

  return 0;
}
