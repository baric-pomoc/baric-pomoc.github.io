"""Cut list, shared by edit.py and audio.py: (start in seconds, shot, dissolve in frames). A '|' makes a split screen: left shot : its crop centre | right shot : its crop centre."""
D = 165; FPS = 30; N = D*FPS
CUTS = [(0, 'l_aerial'), (4.2, 'c_drive', 10), (7.0, 'c_pass', 6), (9.5, 'b_raise', 6), (11.9, 'l_pent', 10),
        (14.65, 'q_face', 12), (17.0, 'i_phone', 5), (19.1, 'd_night', 6), (20.95, 'g_bal', 5), (22.75, 'b_bills', 4), (24.6, 'q_buy', 5), (26.65, 'n_wallet', 8), (30.35, 'g_cycle', 6), (33.2, 'q_shock', 6),
        (35.1, 'l_watch', 12), (37.5, 'k_lux', 6), (39.6, 'r_watch', 6), (41.8, 'p_prod', 6), (44.3, 'b_home', 10), (47.45, 'b_buy', 6), (49.15, 'b_shop', 5), (50.55, 'p_prod+', 6),
        (53.55, 'p_scroll:.50|m_work:.60', 8), (57.0, 'g_infl', 8), (61.25, 'c_scroll:.50|m_screen:.40', 6), (64.9, 'p_unused', 6), (67.5, 'g_free', 8),
        (72.85, 'i_look', 14), (76.65, 'w_keep', 8), (78.7, 'm_read', 6), (80.6, 'g_grow', 8), (83.5, 'w_car', 8), (85.95, 'l_lobby', 8), (88.5, 'l_coast', 8), (90.7, 'w_bill', 5), (93.3, 'n_modest', 10), (96.5, 'n_folio', 6), (98.0, 's_present', 6), (99.7, 'g_worth', 6),
        (102.15, 'r_window', 12), (103.9, 'p_box', 8), (107.75, 'k_review', 10), (110.95, 'l_desk+', 8), (114.2, 'd_work', 10), (116.5, 'g_port', 6), (119.0, 'i_pull', 14),
        (123.3, 'q_office', 12), (125.85, 'n_ask', 8), (130.1, 'n_build', 8), (134.45, 'g_dollar', 8), (137.5, 'w_sky', 12),
        (140.3, 'c_desk', 12), (142.35, 'p_calm', 10), (145.8, 'c_home', 12), (149.25, 'c_free', 10), (151.75, 'w_free', 10), (154.6, 'n_final', 24)]
