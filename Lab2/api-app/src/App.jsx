import React, { useState } from 'react';
import { FixedSizeList as List } from 'react-window';
import './index.css';

const API_URL = 'https://restcountries.com/v3.1/all?fields=name,capital,population,flags,cca3,region,subregion';
const STORAGE_KEY = 'countries_data_v1';

export default function App() {
  const [data, setData] = useState([]);
  const [dataSource, setDataSource] = useState('');

  const loadData = async () => {
    const cached = localStorage.getItem(STORAGE_KEY);
    
    if (cached) {
      setData(JSON.parse(cached));
      setDataSource('local');
      return;
    }

try {
      const response = await fetch(API_URL);
      const result = await response.json();

      const fullData = Array.isArray(result) ? result : (result.results || []);

      if (!Array.isArray(fullData) || fullData.length === 0) {
         throw new Error(`Nieprawidłowy ładunek danych API: ${JSON.stringify(result)}`);
      }

      const subsetData = fullData.map(item => ({
        id: item.cca3 || item.name?.common,
        name: item.name?.common || item.name,
        capital: item.capital ? (Array.isArray(item.capital) ? item.capital[0] : item.capital) : 'Brak',
        population: item.population || 0,
        flag: item.flags?.svg || item.image
      }));

      localStorage.setItem(STORAGE_KEY, JSON.stringify(subsetData));

      setData(fullData);
      setDataSource('api');
    } catch (error) {
      console.error("Fetch error:", error);
    }
  };

  const clearStorage = () => {
    localStorage.removeItem(STORAGE_KEY);
    setData([]);
    setDataSource('');
  };

  const Row = ({ index, style }) => {
    const item = data[index];
    const name = item.name?.common || item.name;
    const capital = item.capital ? (Array.isArray(item.capital) ? item.capital[0] : item.capital) : 'Brak';
    const flag = item.flags?.svg || item.flag;

    return (
      <div style={style} className={`list-row ${dataSource}`}>
        <img src={flag} alt={name} className="avatar" style={{ borderRadius: '4px' }} />
        <div className="info">
          <span className="title">{name}</span>
          <span className="details">Stolica: {capital} | Populacja: {item.population}</span>
          {dataSource === 'api' && (
            <span className="api-extra">
              Region: {item.region} | Subregion: {item.subregion}
            </span>
          )}
        </div>
      </div>
    );
  };

  return (
    <div className="app-container">
      <div className="controls">
        <button onClick={loadData}>Załaduj dane</button>
        <button onClick={clearStorage}>Wyczyść cache (LocalStorage)</button>
        <div className="status-indicator">
          Źródło aktualnych danych: <span className={`badge ${dataSource}`}>{dataSource || 'Brak'}</span>
        </div>
      </div>

      <div className="list-wrapper">
        {data.length > 0 ? (
          <List
            height={600}
            itemCount={data.length}
            itemSize={90}
            width={'100%'}
          >
            {Row}
          </List>
        ) : (
          <div className="empty-state">Brak danych do wyświetlenia</div>
        )}
      </div>
    </div>
  );
}
