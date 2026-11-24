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

out_dir = fullfile(pwd, '../../outputs/figures');
if ~exist(out_dir, 'dir')
    mkdir(out_dir);
end

% 1. Combined figure
f_comb = figure('Position', [100, 100, 1100, 420], 'Visible', 'off');
subplot(1, 2, 1);
stem(lags, akf, 'filled', 'LineWidth', 1.5, 'MarkerSize', 5, 'Color', [0 0.447 0.741]);
title('Автокорреляционная функция (АКФ) G_1', 'FontSize', 11);
xlabel('Циклический сдвиг (lag) k', 'FontSize', 10);
ylabel('Нормированная АКФ R_{xx}(k)', 'FontSize', 10);
grid on;
ylim([-0.5, 1.1]);
xlim([-1, 31]);
yline(0, 'k-', 'LineWidth', 0.8);
yline(11/31, 'r--', '11/31', 'LabelHorizontalAlignment', 'left');
yline(-1/31, 'g--', '-1/31', 'LabelHorizontalAlignment', 'left');

subplot(1, 2, 2);
stem(lags, vkf, 'filled', 'LineWidth', 1.5, 'MarkerSize', 5, 'Color', [0.85 0.325 0.098]);
title('Взаимная корреляционная функция (ВКФ) G_1 и G_2', 'FontSize', 11);
xlabel('Циклический сдвиг (lag) k', 'FontSize', 10);
ylabel('Нормированная ВКФ R_{xy}(k)', 'FontSize', 10);
grid on;
ylim([-0.5, 1.1]);
xlim([-1, 31]);
yline(0, 'k-', 'LineWidth', 0.8);
yline(9/31, 'r--', '9/31', 'LabelHorizontalAlignment', 'left');
yline(-11/31, 'r--', '-11/31', 'LabelHorizontalAlignment', 'left');

saveas(f_comb, fullfile(out_dir, 'lab03_correlation.png'));
close(f_comb);

% 2. Standalone AKF
f1 = figure('Position', [100, 100, 800, 380], 'Visible', 'off');
stem(lags, akf, 'filled', 'LineWidth', 1.5, 'MarkerSize', 5, 'Color', [0 0.447 0.741]);
title('Периодическая автокорреляционная функция (АКФ) последовательности Голда G_1', 'FontSize', 11);
xlabel('Циклический сдвиг (lag) k', 'FontSize', 10);
ylabel('Нормированная АКФ R_{xx}(k)', 'FontSize', 10);
grid on;
ylim([-0.5, 1.1]);
xlim([-1, 31]);
yline(0, 'k-', 'LineWidth', 0.8);
yline(11/31, 'r--', 'Верхний боковой уровень (11/31)', 'LabelHorizontalAlignment', 'left');
yline(-1/31, 'g--', 'Уровень -1/31', 'LabelHorizontalAlignment', 'left');
saveas(f1, fullfile(out_dir, 'lab03_akf.png'));
close(f1);

% 3. Standalone VKF
f2 = figure('Position', [100, 100, 800, 380], 'Visible', 'off');
stem(lags, vkf, 'filled', 'LineWidth', 1.5, 'MarkerSize', 5, 'Color', [0.85 0.325 0.098]);
title('Взаимная корреляционная функция (ВКФ) последовательностей Голда G_1 и G_2', 'FontSize', 11);
xlabel('Циклический сдвиг (lag) k', 'FontSize', 10);
ylabel('Нормированная ВКФ R_{xy}(k)', 'FontSize', 10);
grid on;
ylim([-0.5, 1.1]);
xlim([-1, 31]);
yline(0, 'k-', 'LineWidth', 0.8);
yline(9/31, 'r--', 'Максимум ВКФ (+9/31)', 'LabelHorizontalAlignment', 'left');
yline(-11/31, 'r--', 'Минимум ВКФ (-11/31)', 'LabelHorizontalAlignment', 'left');
saveas(f2, fullfile(out_dir, 'lab03_vkf.png'));
close(f2);

disp('Successfully exported plots to outputs/figures');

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
