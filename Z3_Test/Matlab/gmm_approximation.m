function gmm_optimization()
    dataset = [11, 5; 9, 9; 0, 9; 5, 9];
    k = 2;
    max_iter = 20;
    desired_predictions = [1, 1, 2, 1];

    [rows, columns] = size(dataset);
    
    mu_init = zeros(k, columns);
    mu = reshape(mu_init', [], 1);
    
    pi_init = [0.5, 0.5];
    pi = pi_init(:);
    
    params_init = [mu; pi];
    
    lb = -inf * ones(size(mu));
    ub = inf * ones(size(mu));
    lb = [lb; zeros(size(pi))];
    ub = [ub; ones(size(pi))];
    
    Aeq = [zeros(1, length(mu)), ones(1, length(pi))];
    beq = 1;

    options = optimoptions('fmincon', 'Display', 'iter', 'Algorithm', 'sqp');
    
    for iter = 1:max_iter
        objective = @(params) gmm_objective(params, dataset, k, columns, rows, desired_predictions);
        nonlcon = @(params) prediction_constraint(params, dataset, k, columns, rows, desired_predictions);

        [params_opt, fval, exitflag, output] = fmincon(objective, params_init, [], [], Aeq, beq, lb, ub, nonlcon, options);
        
        if exitflag <= 0
            disp(['Iteration ', num2str(iter), ': Unsat']);
            break;
        else
            disp(['Iteration ', num2str(iter), ' exitflag: ', num2str(exitflag)]);
            disp(['Iteration ', num2str(iter), ' fval: ', num2str(fval)]);
            disp(['Iteration ', num2str(iter), ' output:']);
            disp(output);
            
            mu_opt = reshape(params_opt(1:k*columns), k, columns);
            pi_opt = params_opt(k*columns + 1:end);
            
            params_init = [mu_opt(:); pi_opt];
            
            disp(['Iteration ', num2str(iter), ' optimized means:']);
            disp(mu_opt);
            disp(['Iteration ', num2str(iter), ' optimized mixing coefficients:']);
            disp(pi_opt);
        end
    end
    
    if exitflag > 0
        gamma = compute_responsibilities(mu_opt, pi_opt, dataset, k, columns, rows);
        predictions = zeros(rows, 1);
        for i = 1:rows
            [~, predictions(i)] = max(gamma(i, :));
        end

        disp('Final Predictions:');
        disp(predictions);
    end
end

function loss = gmm_objective(params, dataset, k, columns, rows, desired_predictions)
    mu = reshape(params(1:k*columns), k, columns);
    pi = params(k*columns + 1:end);

    gamma = compute_responsibilities(mu, pi, dataset, k, columns, rows);

    predictions = zeros(rows, 1);
    for i = 1:rows
        [~, predictions(i)] = max(gamma(i, :));
    end
    
    prediction_loss = sum(predictions ~= desired_predictions');

    log_likelihood = 0;
    for i = 1:rows
        likelihood = 0;
        for j = 1:k
            distance_squared = sum((dataset(i, :) - mu(j, :)).^2);
            likelihood = likelihood + pi(j) * exp(-distance_squared / 2);
        end
        log_likelihood = log_likelihood + log(likelihood);
    end

    loss = -log_likelihood + 1e6 * prediction_loss;
end

function gamma = compute_responsibilities(mu, pi, dataset, k, columns, rows)
    gamma = zeros(rows, k);
    for i = 1:rows
        for j = 1:k
            distance_squared = sum((dataset(i, :) - mu(j, :)).^2);
            gamma(i, j) = pi(j) * exp(-distance_squared / 2);
        end
        gamma(i, :) = gamma(i, :) / sum(gamma(i, :));
    end
end

function [c, ceq] = prediction_constraint(params, dataset, k, columns, rows, desired_predictions)
    mu = reshape(params(1:k*columns), k, columns);
    pi = params(k*columns + 1:end);

    gamma = compute_responsibilities(mu, pi, dataset, k, columns, rows);

    predictions = zeros(rows, 1);
    for i = 1:rows
        [~, predictions(i)] = max(gamma(i, :));
    end
    
    ceq = double(predictions' ~= desired_predictions);
    c = [];
end

