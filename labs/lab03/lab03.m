regX = bitget(8, 1:5);
regY = bitget(15, 1:5);
N = 31;
G1 = gold_gen(regX, regY, N);

regX2 = bitget(9, 1:5);
regY2 = bitget(10, 1:5);
G2 = gold_gen(regX2, regY2, N);

s1 = 1 - 2 * G1;
s2 = 1 - 2 * G2;

lags = 0:(N-1);
akf = zeros(1, N);
vkf = zeros(1, N);

for k = 0:(N-1)
    akf(k+1) = sum(s1 .* circshift(s1, [0, k])) / N;
    vkf(k+1) = sum(s1 .* circshift(s2, [0, k])) / N;
end

fig = figure('Position', [100, 100, 1000, 420]);
subplot(1, 2, 1);
stem(lags, akf, 'filled', 'LineWidth', 1.5, 'MarkerSize', 5);
title('Автокорреляционная функция (АКФ) G_1');
xlabel('Сдвиг (lag) k');
ylabel('Нормированная АКФ R_{xx}(k)');
grid on;
ylim([-0.5, 1.1]);
xlim([-1, 31]);

subplot(1, 2, 2);
stem(lags, vkf, 'filled', 'LineWidth', 1.5, 'MarkerSize', 5);
title('Взаимная корреляционная функция (ВКФ) G_1 и G_2');
xlabel('Сдвиг (lag) k');
ylabel('Нормированная ВКФ R_{xy}(k)');
grid on;
ylim([-0.5, 1.1]);
xlim([-1, 31]);

if ~exist('outputs/figures', 'dir')
    mkdir('outputs/figures');
end
saveas(fig, 'outputs/figures/lab03_correlation.png');
close(fig);

disp('G1:');
fprintf('%d', G1);
fprintf('\n\nG2:\n');
fprintf('%d', G2);
fprintf('\n\nAKF (R * 31):\n');
disp(round(akf * 31));
fprintf('VKF (R * 31):\n');
disp(round(vkf * 31));


function result = gold_gen(X, Y, N)
    result = zeros(1, N);
    for i = 1:N
        result(N - i + 1) = xor(X(1), Y(1));
        bX = xor(X(2), X(1));
        bY = xor(Y(4), Y(1));
        X = [X(2:5), bX];
        Y = [Y(2:5), bY];
    end
end
