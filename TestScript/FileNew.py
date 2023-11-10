import pickle
import os
def record_variable():
    def inner(f):
        def init(*args, **kwargs):
            saveFileName = 'AP_Variables/'+args[2]+'_'+args[1]+'_'+str(args[3])+'.pkl'
            output = open(saveFileName, 'ab')
            pickle.dump(args[0], output)
            output.close()
        return init
    return inner
@record_variable()
def _store_variable(v, vn, f, k):
    pass
def second_run_compare(variable, variableName, functionName, lineCount):
    filePath = f'AP_Variables/{functionName}_{variableName}_{lineCount}.pkl'
    if os.path.exists(filePath):
        pickle_objects = []
        with open(filePath, 'rb') as f:
            while True:
                try:
                    pickle_objects.append(pickle.load(f))
                except EOFError:
                    break
        os.remove(filePath)
        _old_variable = pickle_objects.pop(0)
        if _old_variable != variable:
            print(f'First difference at line {lineCount} and variable {variableName}')
        for pick_obj in pickle_objects:
            _store_variable(pick_obj, variableName, functionName, lineCount)
"""Affinity Propagation clustering algorithm."""

# Author: Alexandre Gramfort alexandre.gramfort@inria.fr
#        Gael Varoquaux gael.varoquaux@normalesup.org

# License: BSD 3 clause

import numpy as np
import warnings
import math

from ..exceptions import ConvergenceWarning
from ..base import BaseEstimator, ClusterMixin
from ..utils import as_float_array, check_random_state
from ..utils.deprecation import deprecated
from ..utils.validation import check_is_fitted, _deprecate_positional_args
from ..metrics import euclidean_distances
from ..metrics import pairwise_distances_argmin
from .._config import config_context



def _equal_similarities_and_preferences(S, preference):
    def all_equal_preferences():
        return np.all(preference == preference.flat[0])

    def all_equal_similarities():
        # Create mask to ignore diagonal of S
        mask = np.ones(S.shape, dtype=bool)
#<SecondRun>        second_run_compare(mask, 'mask', 'all_equal_similarities', 24)
        _store_variable(mask, 'mask', 'all_equal_similarities', 24) #<FirstRun>
        np.fill_diagonal(mask, 0)

        return np.all(S[mask].flat == S[mask].flat[0])

    return all_equal_preferences() and all_equal_similarities()


@_deprecate_positional_args
def affinity_propagation(S, *, preference=None, convergence_iter=15,
                         max_iter=200, damping=0.5, copy=True, verbose=False,
                         return_n_iter=False, random_state='warn'):
    """Perform Affinity Propagation Clustering of data.
    Read more in the :ref:`User Guide <affinity_propagation>`.
    Parameters
    ----------
    S : array-like of shape (n_samples, n_samples)
        Matrix of similarities between points.
    preference : array-like of shape (n_samples,) or float, default=None
#<SecondRun>    second_run_compare(preference:array-likeofshape(n_samples, 'preference:array-likeofshape(n_samples', 'affinity_propagation', 39)
    _store_variable(preference:array-likeofshape(n_samples, 'preference:array-likeofshape(n_samples', 'affinity_propagation', 39) #<FirstRun>
#<SecondRun>    second_run_compare()orfloat, ')orfloat', 'affinity_propagation', 39)
    _store_variable()orfloat, ')orfloat', 'affinity_propagation', 39) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 39)
    _store_variable(default, 'default', 'affinity_propagation', 39) #<FirstRun>
        Preferences for each point - points with larger values of
        preferences are more likely to be chosen as exemplars. The number of
        exemplars, i.e. of clusters, is influenced by the input preferences
        value. If the preferences are not passed as arguments, they will be
        set to the median of the input similarities (resulting in a moderate
        number of clusters). For a smaller amount of clusters, this can be set
        to the minimum value of the similarities.
    convergence_iter : int, default=15
#<SecondRun>    second_run_compare(convergence_iter:int, 'convergence_iter:int', 'affinity_propagation', 46)
    _store_variable(convergence_iter:int, 'convergence_iter:int', 'affinity_propagation', 46) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 46)
    _store_variable(default, 'default', 'affinity_propagation', 46) #<FirstRun>
        Number of iterations with no change in the number
        of estimated clusters that stops the convergence.
    max_iter : int, default=200
#<SecondRun>    second_run_compare(max_iter:int, 'max_iter:int', 'affinity_propagation', 48)
    _store_variable(max_iter:int, 'max_iter:int', 'affinity_propagation', 48) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 48)
    _store_variable(default, 'default', 'affinity_propagation', 48) #<FirstRun>
        Maximum number of iterations
    damping : float, default=0.5
#<SecondRun>    second_run_compare(damping:float, 'damping:float', 'affinity_propagation', 49)
    _store_variable(damping:float, 'damping:float', 'affinity_propagation', 49) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 49)
    _store_variable(default, 'default', 'affinity_propagation', 49) #<FirstRun>
        Damping factor between 0.5 and 1.
    copy : bool, default=True
#<SecondRun>    second_run_compare(copy:bool, 'copy:bool', 'affinity_propagation', 50)
    _store_variable(copy:bool, 'copy:bool', 'affinity_propagation', 50) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 50)
    _store_variable(default, 'default', 'affinity_propagation', 50) #<FirstRun>
        If copy is False, the affinity matrix is modified inplace by the
        algorithm, for memory efficiency.
    verbose : bool, default=False
#<SecondRun>    second_run_compare(verbose:bool, 'verbose:bool', 'affinity_propagation', 52)
    _store_variable(verbose:bool, 'verbose:bool', 'affinity_propagation', 52) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 52)
    _store_variable(default, 'default', 'affinity_propagation', 52) #<FirstRun>
        The verbosity level.
    return_n_iter : bool, default=False
#<SecondRun>    second_run_compare(return_n_iter:bool, 'return_n_iter:bool', 'affinity_propagation', 53)
    _store_variable(return_n_iter:bool, 'return_n_iter:bool', 'affinity_propagation', 53) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 53)
    _store_variable(default, 'default', 'affinity_propagation', 53) #<FirstRun>
        Whether or not to return the number of iterations.
    random_state : int, RandomState instance or None, default=0
#<SecondRun>    second_run_compare(random_state:int, 'random_state:int', 'affinity_propagation', 54)
    _store_variable(random_state:int, 'random_state:int', 'affinity_propagation', 54) #<FirstRun>
#<SecondRun>    second_run_compare(RandomStateinstanceorNone, 'RandomStateinstanceorNone', 'affinity_propagation', 54)
    _store_variable(RandomStateinstanceorNone, 'RandomStateinstanceorNone', 'affinity_propagation', 54) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 54)
    _store_variable(default, 'default', 'affinity_propagation', 54) #<FirstRun>
        Pseudo-random number generator to control the starting state.
        Use an int for reproducible results across function calls.
        See the :term:`Glossary <random_state>`.
        .. versionadded:: 0.23
            this parameter was previously hardcoded as 0.
    Returns
    -------
    cluster_centers_indices : ndarray of shape (n_clusters,)
        Index of clusters centers.
    labels : ndarray of shape (n_samples,)
        Cluster labels for each point.
    n_iter : int
        Number of iterations run. Returned only if `return_n_iter` is
        set to True.
    Notes
    -----
    For an example, see :ref:`examples/cluster/plot_affinity_propagation.py
    <sphx_glr_auto_examples_cluster_plot_affinity_propagation.py>`.
    When the algorithm does not converge, it returns an empty array as
    ``cluster_center_indices`` and ``-1`` as label for each training sample.
    When all training samples have equal similarities and equal preferences,
    the assignment of cluster centers and labels depends on the preference.
    If the preference is smaller than the similarities, a single cluster center
    and label ``0`` for every sample will be returned. Otherwise, every
    training sample becomes its own cluster center and is assigned a unique
    label.
    References
    ----------
    Brendan J. Frey and Delbert Dueck, "Clustering by Passing Messages
    Between Data Points", Science Feb. 2007
    """
    S = as_float_array(S, copy=copy)
#<SecondRun>    second_run_compare(S, 'S', 'affinity_propagation', 84)
    _store_variable(S, 'S', 'affinity_propagation', 84) #<FirstRun>
    n_samples = S.shape[0]
#<SecondRun>    second_run_compare(n_samples, 'n_samples', 'affinity_propagation', 84)
    _store_variable(n_samples, 'n_samples', 'affinity_propagation', 84) #<FirstRun>

    if S.shape[0] != S.shape[1]:
        raise ValueError("S must be a square array (shape=%s)" % repr(S.shape))

    if preference is None:
        preference = np.median(S)
#<SecondRun>        second_run_compare(preference, 'preference', 'affinity_propagation', 88)
        _store_variable(preference, 'preference', 'affinity_propagation', 88) #<FirstRun>
    if damping < 0.5 or damping >= 1:
        raise ValueError('damping must be >= 0.5 and < 1')

    preference = np.array(preference)
#<SecondRun>    second_run_compare(preference, 'preference', 'affinity_propagation', 91)
    _store_variable(preference, 'preference', 'affinity_propagation', 91) #<FirstRun>

    if (n_samples == 1 or
            _equal_similarities_and_preferences(S, preference)):
        # It makes no sense to run the algorithm in this case, so return 1 or
        # n_samples clusters, depending on preferences
        warnings.warn("All samples have mutually equal similarities. "
                      "Returning arbitrary cluster center(s).")
        if preference.flat[0] >= S.flat[n_samples - 1]:
            return ((np.arange(n_samples), np.arange(n_samples), 0)
                    if return_n_iter
                    else (np.arange(n_samples), np.arange(n_samples)))
        else:
            return ((np.array([0]), np.array([0] * n_samples), 0)
                    if return_n_iter
                    else (np.array([0]), np.array([0] * n_samples)))

    if random_state == 'warn':
        warnings.warn(
            "'random_state' has been introduced in 0.23. It will be set to "
            "None starting from 1.0 (renaming of 0.25) which means that "
            "results will differ at every function call. Set 'random_state' "
            "to None to silence this warning, or to 0 to keep the behavior of "
            "versions <0.23.",
            FutureWarning
        )
        random_state = 0
#<SecondRun>        second_run_compare(random_state, 'random_state', 'affinity_propagation', 116)
        _store_variable(random_state, 'random_state', 'affinity_propagation', 116) #<FirstRun>
    random_state = check_random_state(random_state)
#<SecondRun>    second_run_compare(random_state, 'random_state', 'affinity_propagation', 116)
    _store_variable(random_state, 'random_state', 'affinity_propagation', 116) #<FirstRun>

    # Place preference on the diagonal of S
    S.flat[::(n_samples + 1)] = preference
#<SecondRun>    second_run_compare(S, 'S', 'affinity_propagation', 118)
    _store_variable(S, 'S', 'affinity_propagation', 118) #<FirstRun>

    A = np.zeros((n_samples, n_samples))
#<SecondRun>    second_run_compare(A, 'A', 'affinity_propagation', 119)
    _store_variable(A, 'A', 'affinity_propagation', 119) #<FirstRun>
    R = np.zeros((n_samples, n_samples))  # Initialize messages
#<SecondRun>    second_run_compare(R, 'R', 'affinity_propagation', 119)
    _store_variable(R, 'R', 'affinity_propagation', 119) #<FirstRun>
    # Intermediate results
    tmp = np.zeros((n_samples, n_samples))
#<SecondRun>    second_run_compare(tmp, 'tmp', 'affinity_propagation', 120)
    _store_variable(tmp, 'tmp', 'affinity_propagation', 120) #<FirstRun>

    # Remove degeneracies
    flat_S = [item for sublist in S for item in sublist]
#<SecondRun>    second_run_compare(flat_S, 'flat_S', 'affinity_propagation', 122)
    _store_variable(flat_S, 'flat_S', 'affinity_propagation', 122) #<FirstRun>
    
    S_rand = ((np.finfo(S.dtype).eps * S + np.finfo(S.dtype).tiny * 100) *
            random_state.randn(n_samples, n_samples))
#<SecondRun>    second_run_compare(S_rand, 'S_rand', 'affinity_propagation', 124)
    _store_variable(S_rand, 'S_rand', 'affinity_propagation', 124) #<FirstRun>
    
    S += S_rand
#<SecondRun>    second_run_compare(S, 'S', 'affinity_propagation', 125)
    _store_variable(S, 'S', 'affinity_propagation', 125) #<FirstRun>
    
    
    
    e = np.zeros((n_samples, convergence_iter))
#<SecondRun>    second_run_compare(e, 'e', 'affinity_propagation', 128)
    _store_variable(e, 'e', 'affinity_propagation', 128) #<FirstRun>

    ind = np.arange(n_samples)
#<SecondRun>    second_run_compare(ind, 'ind', 'affinity_propagation', 129)
    _store_variable(ind, 'ind', 'affinity_propagation', 129) #<FirstRun>
    
    
        
    for it in range(max_iter):

        iterStartA = A.flatten()
#<SecondRun>        second_run_compare(iterStartA, 'iterStartA', 'affinity_propagation', 134)
        _store_variable(iterStartA, 'iterStartA', 'affinity_propagation', 134) #<FirstRun>
        np.add(A, S, tmp)

        I = np.argmax(tmp, axis=1)
#<SecondRun>        second_run_compare(I, 'I', 'affinity_propagation', 136)
        _store_variable(I, 'I', 'affinity_propagation', 136) #<FirstRun>
        Y = tmp[ind, I]  # np.max(A + S, axis=1)
#<SecondRun>        second_run_compare(Y, 'Y', 'affinity_propagation', 136)
        _store_variable(Y, 'Y', 'affinity_propagation', 136) #<FirstRun>

        tmp[ind, I] = -np.inf
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 137)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 137) #<FirstRun>
        Y2 = np.max(tmp, axis=1)
#<SecondRun>        second_run_compare(Y2, 'Y2', 'affinity_propagation', 137)
        _store_variable(Y2, 'Y2', 'affinity_propagation', 137) #<FirstRun>

        np.subtract(S, Y[:, None], tmp)
        tmp[ind, I] = S[ind, I] - Y2
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 139)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 139) #<FirstRun>

        # Damping
        tmp *= 1 - damping
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 141)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 141) #<FirstRun>
        R *= damping
#<SecondRun>        second_run_compare(R, 'R', 'affinity_propagation', 141)
        _store_variable(R, 'R', 'affinity_propagation', 141) #<FirstRun>
        R += tmp
#<SecondRun>        second_run_compare(R, 'R', 'affinity_propagation', 141)
        _store_variable(R, 'R', 'affinity_propagation', 141) #<FirstRun>


        np.maximum(R, 0, tmp)
        tmp.flat[::n_samples + 1] = R.flat[::n_samples + 1]
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 144)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 144) #<FirstRun>


        tmp -= np.sum(tmp, axis=0)
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 146)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 146) #<FirstRun>
        dA = np.diag(tmp).copy()
#<SecondRun>        second_run_compare(dA, 'dA', 'affinity_propagation', 146)
        _store_variable(dA, 'dA', 'affinity_propagation', 146) #<FirstRun>
        tmp.clip(0, np.inf, tmp)
        tmp.flat[::n_samples + 1] = dA
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 147)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 147) #<FirstRun>

        # Damping
        tmp *= 1 - damping
#<SecondRun>        second_run_compare(tmp, 'tmp', 'affinity_propagation', 149)
        _store_variable(tmp, 'tmp', 'affinity_propagation', 149) #<FirstRun>
        A *= damping
#<SecondRun>        second_run_compare(A, 'A', 'affinity_propagation', 149)
        _store_variable(A, 'A', 'affinity_propagation', 149) #<FirstRun>
        A -= tmp
#<SecondRun>        second_run_compare(A, 'A', 'affinity_propagation', 149)
        _store_variable(A, 'A', 'affinity_propagation', 149) #<FirstRun>

        # Check for convergence
        E = (np.diag(A) + np.diag(R)) > 0
#<SecondRun>        second_run_compare(E, 'E', 'affinity_propagation', 151)
        _store_variable(E, 'E', 'affinity_propagation', 151) #<FirstRun>
        E_Save = np.diag(A) + np.diag(R)
#<SecondRun>        second_run_compare(E_Save, 'E_Save', 'affinity_propagation', 151)
        _store_variable(E_Save, 'E_Save', 'affinity_propagation', 151) #<FirstRun>
        e[:, it % convergence_iter] = E
#<SecondRun>        second_run_compare(e, 'e', 'affinity_propagation', 151)
        _store_variable(e, 'e', 'affinity_propagation', 151) #<FirstRun>
        K = np.sum(E, axis=0)
#<SecondRun>        second_run_compare(K, 'K', 'affinity_propagation', 151)
        _store_variable(K, 'K', 'affinity_propagation', 151) #<FirstRun>
        
        # print(I)
        se = np.sum(e, axis=1)
#<SecondRun>        second_run_compare(se, 'se', 'affinity_propagation', 153)
        _store_variable(se, 'se', 'affinity_propagation', 153) #<FirstRun>
        

        if it >= convergence_iter:
            se = np.sum(e, axis=1)
#<SecondRun>            second_run_compare(se, 'se', 'affinity_propagation', 156)
            _store_variable(se, 'se', 'affinity_propagation', 156) #<FirstRun>
            unconverged = (np.sum((se == convergence_iter) + (se == 0))
                           != n_samples)
#<SecondRun>            second_run_compare(unconverged, 'unconverged', 'affinity_propagation', 157)
            _store_variable(unconverged, 'unconverged', 'affinity_propagation', 157) #<FirstRun>
            if (not unconverged and (K > 0)) or (it == max_iter):
                #print("in")
                never_converged = False
#<SecondRun>                second_run_compare(never_converged, 'never_converged', 'affinity_propagation', 159)
                _store_variable(never_converged, 'never_converged', 'affinity_propagation', 159) #<FirstRun>
                if verbose:
                    print("Converged after %d iterations." % it)
                break
    else:
        never_converged = True
#<SecondRun>        second_run_compare(never_converged, 'never_converged', 'affinity_propagation', 163)
        _store_variable(never_converged, 'never_converged', 'affinity_propagation', 163) #<FirstRun>
        if verbose:
            print("Did not converge")

    I = np.flatnonzero(E)
#<SecondRun>    second_run_compare(I, 'I', 'affinity_propagation', 166)
    _store_variable(I, 'I', 'affinity_propagation', 166) #<FirstRun>
    K = I.size  # Identify exemplars
#<SecondRun>    second_run_compare(K, 'K', 'affinity_propagation', 166)
    _store_variable(K, 'K', 'affinity_propagation', 166) #<FirstRun>

    if K > 0 and not never_converged:
        c = np.argmax(S[:, I], axis=1)
#<SecondRun>        second_run_compare(c, 'c', 'affinity_propagation', 168)
        _store_variable(c, 'c', 'affinity_propagation', 168) #<FirstRun>
        c[I] = np.arange(K)  # Identify clusters
#<SecondRun>        second_run_compare(c, 'c', 'affinity_propagation', 168)
        _store_variable(c, 'c', 'affinity_propagation', 168) #<FirstRun>
        # Refine the final set of exemplars and clusters and return results
        for k in range(K):
            ii = np.where(c == k)[0]
#<SecondRun>            second_run_compare(ii, 'ii', 'affinity_propagation', 170)
            _store_variable(ii, 'ii', 'affinity_propagation', 170) #<FirstRun>
            j = np.argmax(np.sum(S[ii[:, np.newaxis], ii], axis=0))
#<SecondRun>            second_run_compare(j, 'j', 'affinity_propagation', 170)
            _store_variable(j, 'j', 'affinity_propagation', 170) #<FirstRun>
            I[k] = ii[j]
#<SecondRun>            second_run_compare(I, 'I', 'affinity_propagation', 170)
            _store_variable(I, 'I', 'affinity_propagation', 170) #<FirstRun>

        c = np.argmax(S[:, I], axis=1)
#<SecondRun>        second_run_compare(c, 'c', 'affinity_propagation', 171)
        _store_variable(c, 'c', 'affinity_propagation', 171) #<FirstRun>
        c[I] = np.arange(K)
#<SecondRun>        second_run_compare(c, 'c', 'affinity_propagation', 171)
        _store_variable(c, 'c', 'affinity_propagation', 171) #<FirstRun>
        labels = I[c]
#<SecondRun>        second_run_compare(labels, 'labels', 'affinity_propagation', 171)
        _store_variable(labels, 'labels', 'affinity_propagation', 171) #<FirstRun>
        # Reduce labels to a sorted, gapless, list 
        cluster_centers_indices = np.unique(labels)
#<SecondRun>        second_run_compare(cluster_centers_indices, 'cluster_centers_indices', 'affinity_propagation', 172)
        _store_variable(cluster_centers_indices, 'cluster_centers_indices', 'affinity_propagation', 172) #<FirstRun>
        labels = np.searchsorted(cluster_centers_indices, labels)
#<SecondRun>        second_run_compare(labels, 'labels', 'affinity_propagation', 172)
        _store_variable(labels, 'labels', 'affinity_propagation', 172) #<FirstRun>
    else:
        warnings.warn("Affinity propagation did not converge, this model "
                      "will not have any cluster centers.", ConvergenceWarning)
        labels = np.array([-1] * n_samples)
#<SecondRun>        second_run_compare(labels, 'labels', 'affinity_propagation', 175)
        _store_variable(labels, 'labels', 'affinity_propagation', 175) #<FirstRun>
        cluster_centers_indices = []
#<SecondRun>        second_run_compare(cluster_centers_indices, 'cluster_centers_indices', 'affinity_propagation', 175)
        _store_variable(cluster_centers_indices, 'cluster_centers_indices', 'affinity_propagation', 175) #<FirstRun>

    if return_n_iter:
        return cluster_centers_indices, labels, it + 1
    else:
        return cluster_centers_indices, labels


class AffinityPropagation(ClusterMixin, BaseEstimator):
    """Perform Affinity Propagation Clustering of data.
    Read more in the :ref:`User Guide <affinity_propagation>`.
    Parameters
    ----------
    damping : float, default=0.5
#<SecondRun>    second_run_compare(damping:float, 'damping:float', 'affinity_propagation', 186)
    _store_variable(damping:float, 'damping:float', 'affinity_propagation', 186) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 186)
    _store_variable(default, 'default', 'affinity_propagation', 186) #<FirstRun>
        Damping factor (between 0.5 and 1) is the extent to
        which the current value is maintained relative to
        incoming values (weighted 1 - damping). This in order
        to avoid numerical oscillations when updating these
        values (messages).
    max_iter : int, default=200
#<SecondRun>    second_run_compare(max_iter:int, 'max_iter:int', 'affinity_propagation', 191)
    _store_variable(max_iter:int, 'max_iter:int', 'affinity_propagation', 191) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 191)
    _store_variable(default, 'default', 'affinity_propagation', 191) #<FirstRun>
        Maximum number of iterations.
    convergence_iter : int, default=15
#<SecondRun>    second_run_compare(convergence_iter:int, 'convergence_iter:int', 'affinity_propagation', 192)
    _store_variable(convergence_iter:int, 'convergence_iter:int', 'affinity_propagation', 192) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 192)
    _store_variable(default, 'default', 'affinity_propagation', 192) #<FirstRun>
        Number of iterations with no change in the number
        of estimated clusters that stops the convergence.
    copy : bool, default=True
#<SecondRun>    second_run_compare(copy:bool, 'copy:bool', 'affinity_propagation', 194)
    _store_variable(copy:bool, 'copy:bool', 'affinity_propagation', 194) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 194)
    _store_variable(default, 'default', 'affinity_propagation', 194) #<FirstRun>
        Make a copy of input data.
    preference : array-like of shape (n_samples,) or float, default=None
#<SecondRun>    second_run_compare(preference:array-likeofshape(n_samples, 'preference:array-likeofshape(n_samples', 'affinity_propagation', 195)
    _store_variable(preference:array-likeofshape(n_samples, 'preference:array-likeofshape(n_samples', 'affinity_propagation', 195) #<FirstRun>
#<SecondRun>    second_run_compare()orfloat, ')orfloat', 'affinity_propagation', 195)
    _store_variable()orfloat, ')orfloat', 'affinity_propagation', 195) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 195)
    _store_variable(default, 'default', 'affinity_propagation', 195) #<FirstRun>
        Preferences for each point - points with larger values of
        preferences are more likely to be chosen as exemplars. The number
        of exemplars, ie of clusters, is influenced by the input
        preferences value. If the preferences are not passed as arguments,
        they will be set to the median of the input similarities.
    affinity : {'euclidean', 'precomputed'}, default='euclidean'
#<SecondRun>    second_run_compare(affinity:{'euclidean', 'affinity:{'euclidean'', 'affinity_propagation', 200)
    _store_variable(affinity:{'euclidean', 'affinity:{'euclidean'', 'affinity_propagation', 200) #<FirstRun>
#<SecondRun>    second_run_compare('precomputed'}, ''precomputed'}', 'affinity_propagation', 200)
    _store_variable('precomputed'}, ''precomputed'}', 'affinity_propagation', 200) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 200)
    _store_variable(default, 'default', 'affinity_propagation', 200) #<FirstRun>
        Which affinity to use. At the moment 'precomputed' and
        ``euclidean`` are supported. 'euclidean' uses the
        negative squared euclidean distance between points.
    verbose : bool, default=False
#<SecondRun>    second_run_compare(verbose:bool, 'verbose:bool', 'affinity_propagation', 203)
    _store_variable(verbose:bool, 'verbose:bool', 'affinity_propagation', 203) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 203)
    _store_variable(default, 'default', 'affinity_propagation', 203) #<FirstRun>
        Whether to be verbose.
    random_state : int, RandomState instance or None, default=0
#<SecondRun>    second_run_compare(random_state:int, 'random_state:int', 'affinity_propagation', 204)
    _store_variable(random_state:int, 'random_state:int', 'affinity_propagation', 204) #<FirstRun>
#<SecondRun>    second_run_compare(RandomStateinstanceorNone, 'RandomStateinstanceorNone', 'affinity_propagation', 204)
    _store_variable(RandomStateinstanceorNone, 'RandomStateinstanceorNone', 'affinity_propagation', 204) #<FirstRun>
#<SecondRun>    second_run_compare(default, 'default', 'affinity_propagation', 204)
    _store_variable(default, 'default', 'affinity_propagation', 204) #<FirstRun>
        Pseudo-random number generator to control the starting state.
        Use an int for reproducible results across function calls.
        See the :term:`Glossary <random_state>`.
        .. versionadded:: 0.23
            this parameter was previously hardcoded as 0.
    Attributes
    ----------
    cluster_centers_indices_ : ndarray of shape (n_clusters,)
        Indices of cluster centers.
    cluster_centers_ : ndarray of shape (n_clusters, n_features)
        Cluster centers (if affinity != ``precomputed``).
    labels_ : ndarray of shape (n_samples,)
        Labels of each point.
    affinity_matrix_ : ndarray of shape (n_samples, n_samples)
        Stores the affinity matrix used in ``fit``.
    n_iter_ : int
        Number of iterations taken to converge.
    Notes
    -----
    For an example, see :ref:`examples/cluster/plot_affinity_propagation.py
    <sphx_glr_auto_examples_cluster_plot_affinity_propagation.py>`.
    The algorithmic complexity of affinity propagation is quadratic
    in the number of points.
    When ``fit`` does not converge, ``cluster_centers_`` becomes an empty
    array and all training samples will be labelled as ``-1``. In addition,
    ``predict`` will then label every sample as ``-1``.
    When all training samples have equal similarities and equal preferences,
    the assignment of cluster centers and labels depends on the preference.
    If the preference is smaller than the similarities, ``fit`` will result in
    a single cluster center and label ``0`` for every sample. Otherwise, every
    training sample becomes its own cluster center and is assigned a unique
    label.
    References
    ----------
    Brendan J. Frey and Delbert Dueck, "Clustering by Passing Messages
    Between Data Points", Science Feb. 2007
    Examples
    --------
    >>> from sklearn.cluster import AffinityPropagation
    >>> import numpy as np
    >>> X = np.array([[1, 2], [1, 4], [1, 0],
    ...               [4, 2], [4, 4], [4, 0]])
#<SecondRun>    second_run_compare(>>>X, '>>>X', 'affinity_propagation', 245)
    _store_variable(>>>X, '>>>X', 'affinity_propagation', 245) #<FirstRun>
    >>> clustering = AffinityPropagation(random_state=5).fit(X)
#<SecondRun>    second_run_compare(>>>clustering, '>>>clustering', 'affinity_propagation', 245)
    _store_variable(>>>clustering, '>>>clustering', 'affinity_propagation', 245) #<FirstRun>
    >>> clustering
    AffinityPropagation(random_state=5)
#<SecondRun>    second_run_compare(AffinityPropagation(random_state, 'AffinityPropagation(random_state', 'affinity_propagation', 246)
    _store_variable(AffinityPropagation(random_state, 'AffinityPropagation(random_state', 'affinity_propagation', 246) #<FirstRun>
    >>> clustering.labels_
    array([0, 0, 0, 1, 1, 1])
    >>> clustering.predict([[0, 0], [4, 4]])
    array([0, 1])
    >>> clustering.cluster_centers_
    array([[1, 2],
           [4, 2]])
    """
    @_deprecate_positional_args
    def __init__(self, *, damping=.5, max_iter=200, convergence_iter=15,
                 copy=True, preference=None, affinity='euclidean',
                 verbose=False, random_state='warn'):

        self.damping = damping
#<SecondRun>        second_run_compare(self.damping, 'self.damping', '__init__', 257)
        _store_variable(self.damping, 'self.damping', '__init__', 257) #<FirstRun>
        self.max_iter = max_iter
#<SecondRun>        second_run_compare(self.max_iter, 'self.max_iter', '__init__', 257)
        _store_variable(self.max_iter, 'self.max_iter', '__init__', 257) #<FirstRun>
        self.convergence_iter = convergence_iter
#<SecondRun>        second_run_compare(self.convergence_iter, 'self.convergence_iter', '__init__', 257)
        _store_variable(self.convergence_iter, 'self.convergence_iter', '__init__', 257) #<FirstRun>
        self.copy = copy
#<SecondRun>        second_run_compare(self.copy, 'self.copy', '__init__', 257)
        _store_variable(self.copy, 'self.copy', '__init__', 257) #<FirstRun>
        self.verbose = verbose
#<SecondRun>        second_run_compare(self.verbose, 'self.verbose', '__init__', 257)
        _store_variable(self.verbose, 'self.verbose', '__init__', 257) #<FirstRun>
        self.preference = preference
#<SecondRun>        second_run_compare(self.preference, 'self.preference', '__init__', 257)
        _store_variable(self.preference, 'self.preference', '__init__', 257) #<FirstRun>
        self.affinity = affinity
#<SecondRun>        second_run_compare(self.affinity, 'self.affinity', '__init__', 257)
        _store_variable(self.affinity, 'self.affinity', '__init__', 257) #<FirstRun>
        self.random_state = random_state
#<SecondRun>        second_run_compare(self.random_state, 'self.random_state', '__init__', 257)
        _store_variable(self.random_state, 'self.random_state', '__init__', 257) #<FirstRun>

    # TODO: Remove in 1.1
    # mypy error: Decorated property not supported
    @deprecated("Attribute _pairwise was deprecated in "  # type: ignore
                "version 0.24 and will be removed in 1.1 (renaming of 0.26).")
    @property
    def _pairwise(self):
        return self.affinity == "precomputed"

    def _more_tags(self):
        return {'pairwise': self.affinity == 'precomputed'}

    def fit(self, X, y=None):
        """Fit the clustering from features, or affinity matrix.
        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features), or \
                array-like of shape (n_samples, n_samples)
            Training instances to cluster, or similarities / affinities between
            instances if ``affinity='precomputed'``. If a sparse feature matrix
#<SecondRun>            second_run_compare(instancesif``affinity, 'instancesif``affinity', 'fit', 272)
            _store_variable(instancesif``affinity, 'instancesif``affinity', 'fit', 272) #<FirstRun>
            is provided, it will be converted into a sparse ``csr_matrix``.
        y : Ignored
            Not used, present here for API consistency by convention.
        Returns
        -------
        self
        """
        if self.affinity == "precomputed":
            accept_sparse = False
#<SecondRun>            second_run_compare(accept_sparse, 'accept_sparse', 'fit', 279)
            _store_variable(accept_sparse, 'accept_sparse', 'fit', 279) #<FirstRun>
        else:
            accept_sparse = 'csr'
#<SecondRun>            second_run_compare(accept_sparse, 'accept_sparse', 'fit', 280)
            _store_variable(accept_sparse, 'accept_sparse', 'fit', 280) #<FirstRun>
        X = self._validate_data(X, accept_sparse=accept_sparse)
#<SecondRun>        second_run_compare(X, 'X', 'fit', 280)
        _store_variable(X, 'X', 'fit', 280) #<FirstRun>
        if self.affinity == "precomputed":
            self.affinity_matrix_ = X
#<SecondRun>            second_run_compare(self.affinity_matrix_, 'self.affinity_matrix_', 'fit', 281)
            _store_variable(self.affinity_matrix_, 'self.affinity_matrix_', 'fit', 281) #<FirstRun>
        elif self.affinity == "euclidean":
            self.affinity_matrix_ = -euclidean_distances(X, squared=True)
#<SecondRun>            second_run_compare(self.affinity_matrix_, 'self.affinity_matrix_', 'fit', 282)
            _store_variable(self.affinity_matrix_, 'self.affinity_matrix_', 'fit', 282) #<FirstRun>
        else:
            raise ValueError("Affinity must be 'precomputed' or "
                             "'euclidean'. Got %s instead"
                             % str(self.affinity))

        self.cluster_centers_indices_, self.labels_, self.n_iter_ = \
            affinity_propagation(
                self.affinity_matrix_, preference=self.preference,
                max_iter=self.max_iter,
                convergence_iter=self.convergence_iter, damping=self.damping,
                copy=self.copy, verbose=self.verbose, return_n_iter=True,
                random_state=self.random_state)
#<SecondRun>        second_run_compare(self.cluster_centers_indices_, 'self.cluster_centers_indices_', 'fit', 293)
        _store_variable(self.cluster_centers_indices_, 'self.cluster_centers_indices_', 'fit', 293) #<FirstRun>
#<SecondRun>        second_run_compare(self.labels_, 'self.labels_', 'fit', 293)
        _store_variable(self.labels_, 'self.labels_', 'fit', 293) #<FirstRun>
#<SecondRun>        second_run_compare(self.n_iter_, 'self.n_iter_', 'fit', 293)
        _store_variable(self.n_iter_, 'self.n_iter_', 'fit', 293) #<FirstRun>

        if self.affinity != "precomputed":
            self.cluster_centers_ = X[self.cluster_centers_indices_].copy()
#<SecondRun>            second_run_compare(self.cluster_centers_, 'self.cluster_centers_', 'fit', 295)
            _store_variable(self.cluster_centers_, 'self.cluster_centers_', 'fit', 295) #<FirstRun>

        return self

    def predict(self, X):
        """Predict the closest cluster each sample in X belongs to.
        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features)
            New data to predict. If a sparse matrix is provided, it will be
            converted into a sparse ``csr_matrix``.
        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Cluster labels.
        """
        check_is_fitted(self)
        X = self._validate_data(X, reset=False)
#<SecondRun>        second_run_compare(X, 'X', 'predict', 308)
        _store_variable(X, 'X', 'predict', 308) #<FirstRun>
        if not hasattr(self, "cluster_centers_"):
            raise ValueError("Predict method is not supported when "
                             "affinity='precomputed'.")

        if self.cluster_centers_.shape[0] > 0:
            with config_context(assume_finite=True):
#<SecondRun>            second_run_compare(withconfig_context(assume_finite, 'withconfig_context(assume_finite', 'predict', 313)
            _store_variable(withconfig_context(assume_finite, 'withconfig_context(assume_finite', 'predict', 313) #<FirstRun>
                return pairwise_distances_argmin(X, self.cluster_centers_)
        else:
            warnings.warn("This model does not have any cluster centers "
                          "because affinity propagation did not converge. "
                          "Labeling every sample as '-1'.", ConvergenceWarning)
            return np.array([-1] * X.shape[0])

    def fit_predict(self, X, y=None):
        """Fit the clustering from features or affinity matrix, and return
        cluster labels.
        Parameters
        ----------
        X : {array-like, sparse matrix} of shape (n_samples, n_features), or \
                array-like of shape (n_samples, n_samples)
            Training instances to cluster, or similarities / affinities between
            instances if ``affinity='precomputed'``. If a sparse feature matrix
#<SecondRun>            second_run_compare(instancesif``affinity, 'instancesif``affinity', 'fit_predict', 326)
            _store_variable(instancesif``affinity, 'instancesif``affinity', 'fit_predict', 326) #<FirstRun>
            is provided, it will be converted into a sparse ``csr_matrix``.
        y : Ignored
            Not used, present here for API consistency by convention.
        Returns
        -------
        labels : ndarray of shape (n_samples,)
            Cluster labels.
        """
        return super().fit_predict(X, y)
