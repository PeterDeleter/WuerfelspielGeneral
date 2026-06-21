from collections import defaultdict, Counter

def initialize_transitions(num_players, num_values):
    num_transitions = num_values ** num_players
    trans = []
    for i in range (num_transitions):
        trans.append([])
        for j in range(num_players):
            trans[i].append((i // (n_values ** j)) % num_values)
        m_val = min(trans[i])
        for j in range(num_players):
            trans[i][j] -= m_val
        trans[i].reverse()      #looks better that way around
        trans[i] = tuple(trans[i])
    trans = Counter(trans)
    print(len(trans))
    return trans

def sort_and_normalize(state_current):
    state_norm_sort = defaultdict(int)
    for k, v in state_current.items():
        min_val = min(k)
        k_norm = []
        if k:
            for i in range(len(k)):
                k_norm.append(k[i] - min_val)
        k_norm.sort()
        state_norm_sort[tuple(k_norm)] += v
    return state_norm_sort


def step(state_current, trans, win_cond):
    total_wins = 0
    total_games = 0
    state_next = defaultdict(int)
    for k, v in state_current.items():
        for t, m in trans.items():
            key_next = []
            for i in range(len(t)):
                key_next.append(t[i] + k[i])
            if is_won(key_next, win_cond):
                total_wins += v * m
            else:
                state_next[tuple(key_next)] += v * m
            total_games += v * m
    return state_next, total_wins, total_games

def is_won(game_state, win_cond):
    vals = defaultdict(int)
    for i in range(len(game_state)):
        vals[game_state[i]] += 1
        if vals[game_state[i]] >= win_cond:
            return True
    return False

def round_one(trans, win_cond):      #handles the first round bc it uniquely starts from a won game
    total_wins = 0
    state_next = defaultdict(int)
    for k, v in trans.items():
        key_next = k
        if is_won(key_next, win_cond):
            total_wins += v
        else:
            state_next[tuple(key_next)] = v
    total_games = len(trans)
    return state_next, total_wins, total_games

if __name__ == '__main__':
    n_players = int(input("n_players: "))
    win_condition = int(input("win_condition: "))
    n_values = int(input("n_values: "))
    depth = int(input("depth: "))

    state = defaultdict(int)
    init_state = []
    for player in range(n_players):
        init_state.append(0)
    state[tuple(init_state)] = 1

    transitions = initialize_transitions(n_players, n_values)

    state, n_wins, n_games = round_one(transitions, win_condition)
    pct = (n_wins / n_games) * 100
    cum_pct = pct
    print(n_wins, n_games, pct, cum_pct)
    for g in range(depth - 1):
        state, n_wins, n_games = step(state, transitions, win_condition)
        state = sort_and_normalize(state)
        print(len(state))
        pct = (n_wins / n_games) * 100
        cum_pct += pct
        print(n_wins, n_games, pct, cum_pct)


