import React, { useState } from 'react';
import { FixedSizeList as List } from 'react-window';
import './index.css';

const API_URL = 'https://rickandmortyapi.com/api/character';
const STORAGE_KEY = 'rick_morty_data_v1';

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
      const fullData = result.results;

      const subsetData = fullData.map(item => ({
        id: item.id,
        name: item.name,
        species: item.species,
        image: item.image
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
    return (
      <div style={style} className={`list-row ${dataSource}`}>
        <img src={item.image} alt={item.name} className="avatar" />
        <div className="info">
          <span className="title">{item.name}</span>
          <span className="details">Gatunek: {item.species}</span>
          {dataSource === 'api' && (
            <span className="api-extra">
              Status: {item.status} | Lokalizacja: {item.location?.name}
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
