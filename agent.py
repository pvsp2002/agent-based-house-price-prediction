from phi.agent import Agent
from phi.model.openai import OpenAIChat
from house_backend import predict_house_price
from dotenv import load_dotenv

load_dotenv()


# ==============================
# Tool Function
# ==============================

def house_price_tool(
    State: str,
    City: str,
    Property_Type: str,
    Furnished_Status: str,
    Public_Transport_Accessibility: str,
    Parking_Space: str,
    Security: str,
    Amenities: str,
    Facing: str,
    Owner_Type: str,
    Availability_Status: str,
    BHK: int,
    Size_in_SqFt: int,
    Price_per_SqFt: int,
    Floor_No: int,
    Total_Floors: int,
    Age_of_Property: int,
    Nearby_Schools: int,
    Nearby_Hospitals: int,
):

    features = {
        "State": State,
        "City": City,
        "Property_Type": Property_Type,
        "Furnished_Status": Furnished_Status,
        "Public_Transport_Accessibility": Public_Transport_Accessibility,
        "Parking_Space": Parking_Space,
        "Security": Security,
        "Amenities": Amenities,
        "Facing": Facing,
        "Owner_Type": Owner_Type,
        "Availability_Status": Availability_Status,
        "BHK": int(BHK),
        "Size_in_SqFt": int(Size_in_SqFt),
        "Price_per_SqFt": int(Price_per_SqFt),
        "Floor_No": int(Floor_No),
        "Total_Floors": int(Total_Floors),
        "Age_of_Property": int(Age_of_Property),
        "Nearby_Schools": int(Nearby_Schools),
        "Nearby_Hospitals": int(Nearby_Hospitals),
    }

    return predict_house_price(features)


# ==============================
# Agent
# ==============================

agent = Agent(
    model=OpenAIChat(model="gpt-4o-mini"),
    tools=[house_price_tool],
    show_tool_calls=True,
) 
