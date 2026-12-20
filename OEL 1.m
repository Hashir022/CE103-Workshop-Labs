clc; clear; close all;

months = {'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'};
kwh = [320, 280, 350, 470, 400, 500];

bar(kwh, 'r');
set(gca, 'XTickLabel', months);
title('Monthly Electricity Consumption');
xlabel('Month');
ylabel('Consumption (kWh)');
legend('kWh', 'Location', 'northwest');
grid on;