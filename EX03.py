import itertools

def esport_matchmaker():

    teams_list = []
    match_schedule = []

    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == '1':
            raw_input = input("--- NHẬP DANH SÁCH ---\nNhập các đội (cách nhau bởi dấu phẩy): ")
            
            temp_teams = [team.strip().upper() for team in raw_input.split(',')]
            
            unique_teams = list(dict.fromkeys(temp_teams)) 
            
            if len(unique_teams) < len(temp_teams):
                print(f"Chú ý: Đã lọc bỏ {len(temp_teams) - len(unique_teams)} tên đội trùng lặp.")
            
            teams_list = unique_teams
            print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

        elif choice == '2':
            if len(teams_list) < 2:
                print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
                continue
            
            if not teams_list:
                print("Danh sách đội tuyển đang rỗng. Vui lòng nhập đội trước.")
                continue

            raw_matches = itertools.combinations(teams_list, 2)
            
            match_schedule = [f"{team_a} vs {team_b}" for team_a, team_b in raw_matches]
            
            print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
            for i, match in enumerate(match_schedule, 1):
                print(f"{i}. {match}")
            
            print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

        elif choice == '3':
            if not match_schedule:
                print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
                continue

            print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
            
            for index, match in enumerate(match_schedule, 1):
                team_a, team_b = match.split(' vs ')
                
                code_a = f"{team_a:<3}".replace(' ', 'X')
                
                
                part_a = team_a[:3]
                if len(part_a) < 3:
                    part_a = f"{part_a:X<3}"
                
                part_b = team_b[:3]
                if len(part_b) < 3:
                    part_b = f"{part_b:X<3}"
                
                match_id = f"M{index:02d}-{part_a}-{part_b}"
                
                print(f"Trận {index} ({match}) -> ID: {match_id}")

        elif choice == '4':
            print("Đóng hệ thống. Chúc các đội thi đấu tốt!")
            break
        
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

if __name__ == "__main__":
    esport_matchmaker()