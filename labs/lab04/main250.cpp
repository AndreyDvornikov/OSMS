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

template <size_t N> bool RX(std::bitset<N> tx, std::bitset<N> G) {
  auto rx_p = TX(tx, G);
  if (rx_p != 0b0) {
    return true;
  } else {
    return false;
  }
}

int main() {
  int N = 31;
  std::bitset<257> primary;
  for (size_t i = 7; i < 257; ++i) {
    primary[i] = rand() % 2;
  }
  std::bitset<257> G = 0b10111011;

  auto rem = TX(primary, G);

  auto tx_p = primary ^ rem;

  int cnt = 0;
  for (int i = 0; i < 257; i++) {
    auto p = tx_p;
    p.flip(i);

    if (RX(p, G))
      cnt++;
  }
  std::cout << "Найдено " << cnt << " / 257 ошибок" << std::endl;

  return 0;
}
