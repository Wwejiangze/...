use anyhow::{Result, anyhow};
use std::process::Command;
use crate::models::FuturesMarketData;

pub struct FuturesClient;

impl FuturesClient {
    pub fn new() -> Self {
        Self
    }

    pub fn fetch_quote(&self, market: u32, symbol: &str) -> Result<String> {
        let output = Command::new("python")
            .arg("scripts/fetch_futures.py")
            .arg(market.to_string())
            .arg(symbol)
            .arg("quote")
            .output()?;

        if !output.status.success() {
            return Err(anyhow!("fetch_quote failed"));
        }

        Ok(String::from_utf8_lossy(&output.stdout).to_string())
    }

    pub fn fetch_history_minute(&self, market: u32, symbol: &str, date: u32) -> Result<String> {
        let output = Command::new("python")
            .arg("scripts/fetch_futures.py")
            .arg(market.to_string())
            .arg(symbol)
            .arg("minute")
            .arg(date.to_string())
            .output()?;

        if !output.status.success() {
            return Err(anyhow!("fetch_history_minute failed"));
        }

        Ok(String::from_utf8_lossy(&output.stdout).to_string())
    }

    pub fn fetch_history_trans(&self, market: u32, symbol: &str, date: u32) -> Result<String> {
        let output = Command::new("python")
            .arg("scripts/fetch_futures.py")
            .arg(market.to_string())
            .arg(symbol)
            .arg("trans")
            .arg(date.to_string())
            .output()?;

        if !output.status.success() {
            return Err(anyhow!("fetch_history_trans failed"));
        }

        Ok(String::from_utf8_lossy(&output.stdout).to_string())
    }
}