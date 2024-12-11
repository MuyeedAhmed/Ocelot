% Define the data as a 2D matrix
X = [-1; 2; 100; 3];

% Reshape the data to be a 2D matrix (4x1) for LOF function
X = reshape(X, [], 1);  % Ensure that X is a column vector (4x1)

% Specify the number of neighbors (k)
k = 2;  % You can modify this as needed

% Calculate the Local Outlier Factor (LOF) scores
[Mdl,tf,s] = lof(X, 'NumNeighbors', k)

Mdl.ScoreThreshold

[tf_test,s_test] = isanomaly(Mdl,X)