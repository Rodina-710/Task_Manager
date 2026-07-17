from dataclasses import dataclass , asdict

@dataclass
class Task:
    id: int
    title: str 
    description:str
    category:str
    priority: str
    status: str
    created_at : str 
    due_date : str

    def to_dict(self):
        return asdict(self)
    

    @staticmethod
    def from_dict(data) :
        return Task(
            id = data["id"],
            title=data["title"],
            description=data["description"],
            category=data["category"],
            priority=data["priority"],
            status=data["status"],
            created_at=data["created_at"],
            due_date=data["due_date"]
        )