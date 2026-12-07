class Twitter:

    def __init__(self):
        self.following = {}
        self.posts = []

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts.append((userId, tweetId))
        return 

    def getNewsFeed(self, userId: int) -> List[int]:
        ans = []
        item = 0
        i = len(self.posts) - 1

        while i >= 0:
            if self.posts[i][0] in self.following.get(userId, set()) or self.posts[i][0] == userId:
                ans.append(self.posts[i][1])
                item += 1
            if item == 10:
                return ans
            i -= 1
        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
            self.following[followerId].add(followeeId)
        else:
            self.following[followerId].add(followeeId)
    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
