class ProfileManager:
    def __init__(self):
        self.profiles = []  # List to store profile details

    def add_profile(self, profile_details):
        self.profiles.append(profile_details)

    def get_profiles(self):
        return self.profiles
