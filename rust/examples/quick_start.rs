use crawlora_seatgeek::{Client, ModelSeatgeekSearchResponseDoc, SeatgeekSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .seatgeek
        .search(SeatgeekSearchParams {
            q: Some("basketball".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelSeatgeekSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
