function gmm_approximation()
    dataset = [11, 5; 9, 9; 0, 9];
    k = 2;
    max_iter = 4;

    [rows, columns] = size(dataset);
    
    mu_init = rand(k, columns);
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
        objective = @(params) gmm_objective(params, dataset, k, columns, rows);

        [params_opt, fval] = fmincon(objective, params_init, [], [], Aeq, beq, lb, ub, [], options);
        
        mu_opt = reshape(params_opt(1:k*columns), k, columns);
        pi_opt = params_opt(k*columns + 1:end);
        
        params_init = [mu_opt(:); pi_opt];
        
        disp(mu_opt);
        disp(pi_opt);
    end

    gamma = compute_responsibilities(mu_opt, pi_opt, dataset, k, columns, rows);
    predictions = zeros(rows, 1);
    for i = 1:rows
        [~, predictions(i)] = max(gamma(i, :));
    end

    disp('Final Predictions:');
    disp(predictions);
end

function loss = gmm_objective(params, dataset, k, columns, rows)
    mu = reshape(params(1:k*columns), k, columns);
    pi = params(k*columns + 1:end);

    gamma = compute_responsibilities(mu, pi, dataset, k, columns, rows);

    log_likelihood = 0;
    for i = 1:rows
        likelihood = 0;
        for j = 1:k
            distance_squared = sum((dataset(i, :) - mu(j, :)).^2);
            likelihood = likelihood + pi(j) * exp(-distance_squared / 2);
        end
        log_likelihood = log_likelihood + log(likelihood);
    end

    loss = -log_likelihood;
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

